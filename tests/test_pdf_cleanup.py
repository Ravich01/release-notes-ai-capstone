"""Tests for plugins/release-notes/scripts/pdf_cleanup.py. Uses temporary folders only."""
import importlib.util
import io
import json
import os
import tempfile
import time
import unittest
from contextlib import redirect_stdout
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "plugins" / "release-notes" / "scripts" / "pdf_cleanup.py"
spec = importlib.util.spec_from_file_location("pdf_cleanup", SCRIPT)
pdf_cleanup = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pdf_cleanup)

DAY = 86400


class PdfCleanupTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / "samples" / "pdf-inputs").mkdir(parents=True)
        (self.root / "smefeed").mkdir()
        (self.root / "rag").mkdir()
        self.now = time.time()

    def tearDown(self):
        self.tmp.cleanup()

    def make_pdf(self, folder, name, age_days=0):
        path = self.root / folder / name
        path.write_bytes(b"%PDF-1.4 test")
        mtime = self.now - age_days * DAY
        os.utime(path, (mtime, mtime))
        return path

    def record(self, rel, names):
        path = self.root / rel
        path.write_text(json.dumps({"processed": [{"pdf": n} for n in names]}), encoding="utf-8")

    def run_script(self, *args):
        out = io.StringIO()
        with redirect_stdout(out):
            code = pdf_cleanup.main(["--root", str(self.root), *args])
        return code, out.getvalue()

    def test_processed_pdf_is_a_candidate_whatever_its_age(self):
        self.make_pdf("smefeed", "done.pdf", age_days=0)
        self.record("smefeed/processed-pdfs.json", ["done.pdf"])
        found = list(pdf_cleanup.candidates(self.root, 3, self.now))
        self.assertEqual([(p.name, r) for p, r in found], [("done.pdf", "processed")])

    def test_samples_pdf_inputs_are_never_candidates(self):
        self.make_pdf("samples/pdf-inputs", "ERN.pdf", age_days=0)
        self.make_pdf("samples/pdf-inputs", "old.pdf", age_days=40)
        self.record("samples/processed-pdfs.json", ["samples/pdf-inputs/ERN.pdf"])
        self.assertEqual(list(pdf_cleanup.candidates(self.root, 3, self.now)), [])

    def test_old_unprocessed_smefeed_pdf_is_a_candidate(self):
        self.make_pdf("smefeed", "old.pdf", age_days=4)
        found = list(pdf_cleanup.candidates(self.root, 3, self.now))
        self.assertEqual([(p.name, r) for p, r in found], [("old.pdf", "older than 3 days")])

    def test_recent_unprocessed_pdf_is_kept(self):
        self.make_pdf("smefeed", "new.pdf", age_days=2)
        self.assertEqual(list(pdf_cleanup.candidates(self.root, 3, self.now)), [])

    def test_exactly_three_days_is_kept(self):
        self.make_pdf("smefeed", "edge.pdf", age_days=3)
        self.assertEqual(list(pdf_cleanup.candidates(self.root, 3, self.now - 1)), [])

    def test_non_pdf_files_are_never_candidates(self):
        path = self.root / "smefeed" / "notes.txt"
        path.write_text("keep me", encoding="utf-8")
        os.utime(path, (self.now - 10 * DAY, self.now - 10 * DAY))
        self.assertEqual(list(pdf_cleanup.candidates(self.root, 3, self.now)), [])

    def test_outputs_folder_is_not_scanned(self):
        (self.root / "outputs" / "consolid_pdf").mkdir(parents=True)
        path = self.root / "outputs" / "consolid_pdf" / "consolidreview.pdf"
        path.write_bytes(b"%PDF")
        os.utime(path, (self.now - 10 * DAY, self.now - 10 * DAY))
        self.assertEqual(list(pdf_cleanup.candidates(self.root, 3, self.now)), [])

    def test_dry_run_deletes_nothing(self):
        path = self.make_pdf("smefeed", "old.pdf", age_days=9)
        code, out = self.run_script()
        self.assertEqual(code, 0)
        self.assertTrue(path.exists())
        self.assertIn("Would delete", out)
        self.assertIn("smefeed/old.pdf", out.replace("\\", "/"))

    def test_apply_deletes_candidates_and_keeps_others(self):
        old = self.make_pdf("smefeed", "old.pdf", age_days=9)
        done = self.make_pdf("smefeed", "done.pdf", age_days=0)
        fresh = self.make_pdf("smefeed", "fresh.pdf", age_days=1)
        sample = self.make_pdf("samples/pdf-inputs", "ERN.pdf", age_days=9)
        self.record("smefeed/processed-pdfs.json", ["done.pdf"])
        code, out = self.run_script("--apply")
        self.assertEqual(code, 0)
        self.assertFalse(old.exists())
        self.assertFalse(done.exists())
        self.assertTrue(fresh.exists())
        self.assertTrue(sample.exists())
        self.assertIn("2 deleted, 0 failed.", out)

    def test_records_are_not_changed(self):
        self.make_pdf("smefeed", "done.pdf", age_days=0)
        self.record("smefeed/processed-pdfs.json", ["done.pdf"])
        before = (self.root / "smefeed" / "processed-pdfs.json").read_text(encoding="utf-8")
        self.run_script("--apply")
        after = (self.root / "smefeed" / "processed-pdfs.json").read_text(encoding="utf-8")
        self.assertEqual(before, after)

    def test_no_candidates_message(self):
        code, out = self.run_script()
        self.assertEqual(code, 0)
        self.assertIn("No PDFs to delete.", out)


class SamplesKeepTests(unittest.TestCase):
    """samples/pdf-inputs keeps only the newest N PDFs (samples.pdf_inputs_keep, default 5)."""

    # Share the helpers without rerunning the PdfCleanupTests cases.
    setUp = PdfCleanupTests.setUp
    tearDown = PdfCleanupTests.tearDown
    make_pdf = PdfCleanupTests.make_pdf
    run_script = PdfCleanupTests.run_script

    def write_config(self, keep):
        (self.root / "config").mkdir(exist_ok=True)
        data = {"samples": {"pdf_inputs_keep": keep}}
        (self.root / "config" / "release-notes.config.json").write_text(json.dumps(data), encoding="utf-8")

    def test_default_keeps_five_newest(self):
        for age in range(7):
            self.make_pdf("samples/pdf-inputs", f"ern{age}.pdf", age_days=age)
        found = [p.name for p, _ in pdf_cleanup.sample_candidates(self.root, pdf_cleanup.samples_keep_default(self.root))]
        self.assertEqual(sorted(found), ["ern5.pdf", "ern6.pdf"])

    def test_keep_from_config(self):
        self.write_config(2)
        for age in range(4):
            self.make_pdf("samples/pdf-inputs", f"ern{age}.pdf", age_days=age)
        code, out = self.run_script()
        self.assertEqual(code, 0)
        self.assertIn("ern2.pdf", out)
        self.assertIn("ern3.pdf", out)
        self.assertNotIn("ern1.pdf", out)

    def test_keep_flag_overrides_config(self):
        self.write_config(2)
        for age in range(4):
            self.make_pdf("samples/pdf-inputs", f"ern{age}.pdf", age_days=age)
        code, out = self.run_script("--keep", "3")
        self.assertIn("ern3.pdf", out)
        self.assertNotIn("ern2.pdf", out)

    def test_apply_deletes_only_the_extra_samples(self):
        self.write_config(1)
        keep_file = self.make_pdf("samples/pdf-inputs", "newest.pdf", age_days=0)
        extra = self.make_pdf("samples/pdf-inputs", "older.pdf", age_days=10)
        (self.root / "samples" / "pdf-inputs" / "README.md").write_text("notes", encoding="utf-8")
        code, out = self.run_script("--apply")
        self.assertEqual(code, 0)
        self.assertTrue(keep_file.exists())
        self.assertFalse(extra.exists())
        self.assertTrue((self.root / "samples" / "pdf-inputs" / "README.md").exists())

    def test_non_pdf_files_are_not_counted(self):
        self.write_config(1)
        self.make_pdf("samples/pdf-inputs", "only.pdf", age_days=0)
        (self.root / "samples" / "pdf-inputs" / "notes.txt").write_text("x", encoding="utf-8")
        (self.root / "samples" / "pdf-inputs" / "other.md").write_text("x", encoding="utf-8")
        self.assertEqual(list(pdf_cleanup.sample_candidates(self.root, 1)), [])

    def test_negative_keep_is_refused(self):
        code, _ = self.run_script("--keep", "-1")
        self.assertEqual(code, 2)


if __name__ == "__main__":
    unittest.main()

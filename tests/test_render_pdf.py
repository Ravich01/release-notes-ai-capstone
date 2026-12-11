import importlib.util
import tempfile
import unittest
from pathlib import Path
from unittest import mock


ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("render_pdf", ROOT / "src" / "render-pdf.py")
render_pdf = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(render_pdf)


class PdfRenderingTests(unittest.TestCase):
    def test_selected_view_replaces_its_pdf_without_creating_draft(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            html_dir = root / "html"
            pdf_dir = root / "pdf"
            html_dir.mkdir()
            source = html_dir / "consolidreview.html"
            source.write_text("<html></html>", encoding="utf-8")
            target = pdf_dir / "consolidreview.pdf"
            pdf_dir.mkdir()
            target.write_bytes(b"old PDF")

            def fake_chrome(command, **_kwargs):
                output = next(arg.split("=", 1)[1] for arg in command if arg.startswith("--print-to-pdf="))
                Path(output).write_bytes(b"new PDF")

            with mock.patch.object(render_pdf, "HTML_DIR", html_dir), \
                    mock.patch.object(render_pdf, "PDF_DIR", pdf_dir), \
                    mock.patch.object(render_pdf, "find_chrome", return_value="chrome"), \
                    mock.patch.object(render_pdf.subprocess, "run", side_effect=fake_chrome) as run:
                render_pdf.render_pdf("review")

            self.assertEqual(target.read_bytes(), b"new PDF")
            self.assertEqual([path.name for path in pdf_dir.iterdir()], ["consolidreview.pdf"])
            self.assertIn(f"{source.resolve().as_uri()}?print=1", run.call_args.args[0])


if __name__ == "__main__":
    unittest.main()

import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock


ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("ingest_inputbase", ROOT / "src" / "ingest-inputbase.py")
ingest = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ingest)


class InputbaseIngestionTests(unittest.TestCase):
    def test_module_matching_rejects_ambiguous_names(self):
        self.assertEqual(ingest.canonical_module("customer supprt"), "Customer Support")
        self.assertEqual(
            ingest.canonical_module("Northwind ERP App - Supply Chain Support"),
            "Supply Chain",
        )
        self.assertIsNone(ingest.canonical_module("Admin and Finance"))

    def test_markdown_sections_inherit_module_and_category(self):
        source = """## Admin Staff Updates
### What's New?
#### Scoped token controls
Admins can rotate tokens. (**Audience:** System admins | **Action:** Configure token policies.)

### Bug Fixes
**Login redirect loop:** Resolved a redirect loop. (**Action:** None.)

## Retail Module Updates
### Known Issues
#### Offline loyalty sync
Duplicate points may occur. **Workaround:** Run the reconciliation tool.
"""

        items = ingest.parse(source)

        self.assertEqual(len(items), 3)
        self.assertEqual(
            [(item["module"], item["category"]) for item in items],
            [
                ("Admin staff", "New feature"),
                ("Admin staff", "Fixed issue"),
                ("Retail", "Known issue"),
            ],
        )
        self.assertEqual(items[0]["audience"], "System admins")
        self.assertEqual(items[0]["action_required"], "Configure token policies")
        self.assertEqual(items[2]["action_required"], "Run the reconciliation tool.")

    def test_missing_category_and_invalid_status_are_reviewed_as_todo(self):
        source = """Heading: Improved regional reports without a category
Audience: Finance analysts
Module: Finance
Status: Completed
"""

        item = ingest.parse(source)[0]

        self.assertEqual(ingest.change_type(item), "improvement")
        self.assertTrue(item["category_inferred"])
        self.assertTrue(item["incomplete"])
        self.assertIsNone(item["status"])
        self.assertEqual(item["status_error"], "Completed")

    def test_matching_existing_change_gets_inputbase_metadata(self):
        summary = "Fixed tax rounding in finance reports."
        source = f"""Heading: {summary}
Category Type: Fixed issue
Audience: Finance analysts
Module: Finance
Status: To Do
"""
        with tempfile.TemporaryDirectory() as temp:
            samples_dir = Path(temp) / "samples"
            samples_dir.mkdir()
            input_path = Path(temp) / "inputbase"
            input_path.write_text(source, encoding="utf-8")
            changes_path = samples_dir / "sample-3-changes.json"
            changes_path.write_text(json.dumps({
                "product": "Northwind Finance App",
                "version": "2.4",
                "date": "2026-11-18",
                "changes": [{
                    "id": "C7",
                    "type": "fix",
                    "summary": summary,
                    "jira": "KAN-77",
                }],
            }), encoding="utf-8")

            with mock.patch.object(ingest, "SAMPLES", samples_dir):
                with mock.patch.object(sys, "argv", ["ingest-inputbase", "--input", str(input_path)]):
                    self.assertEqual(ingest.main(), 0)

            imported = json.loads(changes_path.read_text(encoding="utf-8"))["changes"][0]
            self.assertEqual(imported["id"], "C7")
            self.assertEqual(imported["jira"], "KAN-77")
            self.assertEqual(imported["inputbase_status"], "To Do")

    def test_import_is_idempotent_and_preserves_inputbase_fields(self):
        source = """Heading: Added a new inventory view.
Category Type: New feature
Audience: Store managers
Module: Retail
Status: Review
"""
        with tempfile.TemporaryDirectory() as temp:
            samples_dir = Path(temp) / "samples"
            samples_dir.mkdir()
            input_path = Path(temp) / "inputbase.md"
            input_path.write_text(source, encoding="utf-8")
            changes_path = samples_dir / "sample-2-changes.json"
            changes_path.write_text(json.dumps({
                "product": "Northwind Retail App",
                "version": "2.4",
                "date": "2026-11-18",
                "changes": [],
            }), encoding="utf-8")

            with mock.patch.object(ingest, "SAMPLES", samples_dir):
                with mock.patch.object(sys, "argv", ["ingest-inputbase", "--input", str(input_path)]):
                    self.assertEqual(ingest.main(), 0)
                    self.assertEqual(ingest.main(), 0)

                    imported = json.loads(changes_path.read_text(encoding="utf-8"))
                    imported["changes"][0]["jira"] = "KAN-99"
                    changes_path.write_text(json.dumps(imported), encoding="utf-8")
                    input_path.write_text(source.replace("Status: Review", "Status: Draft"), encoding="utf-8")
                    self.assertEqual(ingest.main(), 0)

            changes = json.loads(changes_path.read_text(encoding="utf-8"))["changes"]
            self.assertEqual(len(changes), 1)
            self.assertEqual(changes[0]["inputbase_status"], "Draft")
            self.assertEqual(changes[0]["action_required"], "None")
            self.assertEqual(changes[0]["module"], "Retail")
            self.assertEqual(changes[0]["jira"], "KAN-99")


if __name__ == "__main__":
    unittest.main()

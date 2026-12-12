import json
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SERVER = ROOT / "mcp-server" / "validator" / "dist" / "index.js"
TERMS = ROOT / "plugins" / "release-notes" / "skills" / "terminology-guard" / "terms.csv"

GOOD = "Northwind 26.12 Release Notes, 2026-12-12\n\n## What's New\n- Added dark mode option in Settings. (All users). Action: None.\n"
BAD = "Release notes\n\n## Changes\n- Fixed the login page. KAN-86. TODO: check. Visit https://wiki.internal.example/page.\n"


def call_server(requests):
    """Send JSON-RPC requests to the built server over stdio and return the replies by id."""
    payload = "\n".join(json.dumps(r) for r in requests) + "\n"
    run = subprocess.run(["node", str(SERVER)], input=payload.encode("utf-8"),
                         capture_output=True, timeout=60, cwd=str(ROOT))
    replies = {}
    for line in run.stdout.decode("utf-8").splitlines():
        if line.strip():
            message = json.loads(line)
            replies[message.get("id")] = message
    return replies


def init():
    return {"jsonrpc": "2.0", "id": 1, "method": "initialize",
            "params": {"protocolVersion": "2025-06-18", "capabilities": {},
                       "clientInfo": {"name": "test", "version": "1"}}}


def tool(id_, name, arguments):
    return {"jsonrpc": "2.0", "id": id_, "method": "tools/call",
            "params": {"name": name, "arguments": arguments}}


class ValidatorServerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        base = Path(cls.tmp.name)
        cls.good = base / "good.md"
        cls.bad = base / "bad.md"
        cls.good.write_text(GOOD, encoding="utf-8")
        cls.bad.write_text(BAD, encoding="utf-8")
        if not SERVER.exists():
            raise unittest.SkipTest("validator is not built: run npm run build in mcp-server/validator")

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_tools_list_has_both_tools_with_schemas(self):
        replies = call_server([init(), {"jsonrpc": "2.0", "id": 2, "method": "tools/list"}])
        tools = {t["name"]: t for t in replies[2]["result"]["tools"]}
        self.assertEqual(set(tools), {"validate_release_note", "terminology_check"})
        self.assertIn("hasBreaking", tools["validate_release_note"]["inputSchema"]["properties"])
        self.assertIn("draftPath", tools["terminology_check"]["inputSchema"]["properties"])

    def test_validate_passes_a_good_draft(self):
        replies = call_server([init(), tool(2, "validate_release_note",
                                            {"draftPath": str(self.good), "termsPath": str(TERMS),
                                             "hasBreaking": False})])
        result = replies[2]["result"]
        self.assertFalse(result["isError"])
        body = json.loads(result["content"][0]["text"])
        self.assertEqual(body["score"], 100)
        self.assertTrue(all(c["pass"] for c in body["checks"]))

    def test_validate_fails_a_bad_draft(self):
        replies = call_server([init(), tool(2, "validate_release_note",
                                            {"draftPath": str(self.bad), "termsPath": str(TERMS),
                                             "hasBreaking": False})])
        body = json.loads(replies[2]["result"]["content"][0]["text"])
        failed = {c["check"] for c in body["checks"] if not c["pass"]}
        self.assertIn("no_ticket_ids", failed)
        self.assertIn("no_placeholders", failed)
        self.assertIn("no_internal_urls", failed)
        self.assertLess(body["score"], 100)

    def test_terminology_check_finds_banned_terms(self):
        replies = call_server([init(), tool(2, "terminology_check",
                                            {"draftPath": str(self.bad), "termsPath": str(TERMS)})])
        body = json.loads(replies[2]["result"]["content"][0]["text"])
        self.assertEqual(body["status"], "NEEDS_REVISION")
        found = {v["found"] for v in body["violations"]}
        self.assertIn("login", found)

    def test_terminology_check_passes_a_clean_draft(self):
        replies = call_server([init(), tool(2, "terminology_check",
                                            {"draftPath": str(self.good), "termsPath": str(TERMS)})])
        body = json.loads(replies[2]["result"]["content"][0]["text"])
        self.assertEqual(body["status"], "PASS")

    def test_missing_file_is_an_error_reply(self):
        replies = call_server([init(), tool(2, "validate_release_note",
                                            {"draftPath": "no-such-file.md", "termsPath": str(TERMS),
                                             "hasBreaking": False})])
        self.assertTrue(replies[2]["result"]["isError"])

    def test_resources_list_and_read(self):
        replies = call_server([init(), {"jsonrpc": "2.0", "id": 2, "method": "resources/list"},
                               {"jsonrpc": "2.0", "id": 3, "method": "resources/read",
                                "params": {"uri": "release-notes://terminology"}}])
        uris = {r["uri"] for r in replies[2]["result"]["resources"]}
        self.assertEqual(uris, {"release-notes://terminology", "release-notes://spelling",
                                "release-notes://jira-rules", "release-notes://checklist"})
        text = replies[3]["result"]["contents"][0]["text"]
        self.assertIn("login", text)

    def test_check_ids_match_the_checklist_skill(self):
        skill = (ROOT / "plugins" / "release-notes" / "skills" / "release-notes-checklist" / "SKILL.md").read_text(encoding="utf-8")
        line = next(l for l in skill.splitlines() if l.startswith("Check ids (must match"))
        listed = [x.strip().rstrip(".") for x in line.split(":", 1)[1].split(",")]
        replies = call_server([init(), tool(2, "validate_release_note",
                                            {"draftPath": str(self.good), "termsPath": str(TERMS),
                                             "hasBreaking": False})])
        body = json.loads(replies[2]["result"]["content"][0]["text"])
        self.assertEqual([c["check"] for c in body["checks"]], listed)


if __name__ == "__main__":
    unittest.main()

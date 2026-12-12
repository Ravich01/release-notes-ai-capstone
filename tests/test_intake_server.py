import importlib.util
import json
import shutil
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("intake_server", ROOT / "mcp-server" / "src" / "intake-server.py")
intake = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(intake)


def request(method, params=None, msg_id=1):
    return {"jsonrpc": "2.0", "id": msg_id, "method": method, "params": params or {}}


class IntakeServerTests(unittest.TestCase):
    def test_initialize_advertises_tools_and_resources(self):
        reply = intake.handle(request("initialize", {"protocolVersion": "2025-06-18"}), intake.DEFAULT_SAMPLES)
        self.assertEqual(set(reply["result"]["capabilities"]), {"tools", "resources"})

    def test_tools_list_names_both_tools(self):
        reply = intake.handle(request("tools/list"), intake.DEFAULT_SAMPLES)
        names = {tool["name"] for tool in reply["result"]["tools"]}
        self.assertEqual(names, {"list_modules", "add_changes"})

    def test_resources_list_names_every_resource(self):
        reply = intake.handle(request("resources/list"), intake.DEFAULT_SAMPLES)
        uris = {r["uri"] for r in reply["result"]["resources"]}
        self.assertEqual(uris, set(intake.RESOURCES))

    def test_resources_read_returns_the_file_text(self):
        uri = "release-notes://spelling"
        reply = intake.handle(request("resources/read", {"uri": uri}), intake.DEFAULT_SAMPLES)
        text = reply["result"]["contents"][0]["text"]
        expected = intake.RESOURCES[uri][1].read_text(encoding="utf-8")
        self.assertEqual(text, expected)
        self.assertIn("misspelled,correct", text)

    def test_resources_read_unknown_uri_is_an_error(self):
        reply = intake.handle(request("resources/read", {"uri": "release-notes://nope"}), intake.DEFAULT_SAMPLES)
        self.assertEqual(reply["error"]["code"], -32002)
        self.assertIn("unknown resource", reply["error"]["message"])

    def test_every_resource_file_exists(self):
        for uri, (_, path, _) in intake.RESOURCES.items():
            self.assertTrue(path.is_file(), f"{uri} points to a missing file: {path}")

    def test_list_modules_tool_returns_modules(self):
        reply = intake.handle(
            request("tools/call", {"name": "list_modules", "arguments": {}}), intake.DEFAULT_SAMPLES)
        self.assertFalse(reply["result"]["isError"])
        self.assertIn("modules", reply["result"]["content"][0]["text"])

    def test_unknown_method_is_an_error(self):
        reply = intake.handle(request("nope/nope"), intake.DEFAULT_SAMPLES)
        self.assertEqual(reply["error"]["code"], -32601)


class AddChangesTests(unittest.TestCase):
    """add_changes writes to samples/, so it runs on a temporary copy of the samples folder."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.samples = Path(self.tmp.name) / "samples"
        self.samples.mkdir()
        for f in intake.DEFAULT_SAMPLES.glob("*.json"):
            if f.name == "jira-map.json" or f.name.endswith("-changes.json"):
                shutil.copy(f, self.samples / f.name)

    def tearDown(self):
        self.tmp.cleanup()

    def call_add(self, summary):
        args = {"module": "Northwind Admin staff App", "changes": [{"summary": summary}]}
        reply = intake.handle(request("tools/call", {"name": "add_changes", "arguments": args}), self.samples)
        return reply["result"]

    def test_add_writes_a_new_change_and_skips_a_duplicate(self):
        first = self.call_add("Adds a test export option for the write test.")
        self.assertFalse(first["isError"])
        body = json.loads(first["content"][0]["text"])
        self.assertEqual(len(body["added"]), 1)
        new_id = body["added"][0]["id"]
        changes = json.loads((self.samples / body["file"]).read_text(encoding="utf-8"))["changes"]
        self.assertTrue(any(c["id"] == new_id for c in changes))
        second = json.loads(self.call_add("Adds a test export option for the write test.")["content"][0]["text"])
        self.assertEqual(second["added"], [])
        self.assertEqual(len(second["skipped"]), 1)


if __name__ == "__main__":
    unittest.main()

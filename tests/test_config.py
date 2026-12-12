"""Tests for plugins/release-notes/scripts/config.py. Uses temporary folders only."""
import importlib.util
import io
import json
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "plugins" / "release-notes" / "scripts" / "config.py"
spec = importlib.util.spec_from_file_location("config", SCRIPT)
config = importlib.util.module_from_spec(spec)
spec.loader.exec_module(config)


class ConfigTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.path = Path(self.tmp.name) / "config" / "release-notes.config.json"

    def tearDown(self):
        self.tmp.cleanup()

    def run_cmd(self, *args):
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            code = config.main(list(args), path=self.path)
        return code, out.getvalue().strip(), err.getvalue().strip()

    def test_init_writes_defaults_and_checks_clean(self):
        code, out, _ = self.run_cmd("init")
        self.assertEqual(code, 0)
        self.assertTrue(self.path.exists())
        self.assertEqual(self.run_cmd("check")[0], 0)

    def test_defaults_match_current_behaviour(self):
        self.assertEqual(config.DEFAULTS["rate_limit"]["mcp_calls_per_server_per_hour"], 300)
        self.assertEqual(config.DEFAULTS["samples"]["pdf_inputs_keep"], 5)
        self.assertFalse(config.DEFAULTS["flags"]["monitor_strict"])
        self.assertEqual(config.DEFAULTS["jira"]["due_date"]["standard"], "2026-12-21")
        self.assertEqual(config.DEFAULTS["jira"]["due_date"]["high"], "2026-12-18")

    def test_every_default_has_a_rule(self):
        keys = {k for k, _ in config.leaves(config.DEFAULTS)}
        self.assertEqual(keys, set(config.RULES))

    def test_set_and_get_bool(self):
        self.assertEqual(self.run_cmd("set", "flags.monitor_strict", "yes")[0], 0)
        self.assertEqual(self.run_cmd("get", "flags.monitor_strict")[1], "true")
        self.assertEqual(self.run_cmd("set", "flags.monitor_strict", "off")[0], 0)
        self.assertEqual(self.run_cmd("get", "flags.monitor_strict")[1], "false")

    def test_set_rate_limit(self):
        self.assertEqual(self.run_cmd("set", "rate_limit.mcp_calls_per_server_per_hour", "150")[0], 0)
        self.assertEqual(self.run_cmd("get", "rate_limit.mcp_calls_per_server_per_hour")[1], "150")

    def test_bad_bool_is_refused_and_file_unchanged(self):
        self.run_cmd("init")
        before = self.path.read_text(encoding="utf-8")
        code, _, err = self.run_cmd("set", "flags.apply_jira_fixes", "maybe")
        self.assertEqual(code, 2)
        self.assertIn("true or false", err)
        self.assertEqual(before, self.path.read_text(encoding="utf-8"))

    def test_rate_limit_out_of_range_is_refused(self):
        self.assertEqual(self.run_cmd("set", "rate_limit.mcp_calls_per_server_per_hour", "0")[0], 2)
        self.assertEqual(self.run_cmd("set", "samples.pdf_inputs_keep", "-1")[0], 2)
        self.assertEqual(self.run_cmd("set", "samples.pdf_inputs_keep", "abc")[0], 2)

    def test_unknown_key_is_refused(self):
        code, _, err = self.run_cmd("set", "flags.not_a_flag", "true")
        self.assertEqual(code, 2)
        self.assertIn("unknown setting", err)

    def test_due_date_must_not_pass_ceiling(self):
        code, _, err = self.run_cmd("set", "jira.due_date.standard", "2027-01-05")
        self.assertEqual(code, 2)
        self.assertIn("later than jira.due_date.ceiling", err)

    def test_invalid_date_is_refused(self):
        self.assertEqual(self.run_cmd("set", "jira.due_date.high", "18/12/2026")[0], 2)

    def test_flow_round_trip(self):
        flow = '[{"from": "To Do", "to": "Review", "transition_id": "51"}]'
        self.assertEqual(self.run_cmd("set", "jira.flow", flow)[0], 0)
        saved = json.loads(self.path.read_text(encoding="utf-8"))
        self.assertEqual(saved["jira"]["flow"], [{"from": "To Do", "to": "Review", "transition_id": "51"}])

    def test_flow_step_must_have_digits_for_transition(self):
        bad = '[{"from": "To Do", "to": "Review", "transition_id": "review"}]'
        self.assertEqual(self.run_cmd("set", "jira.flow", bad)[0], 2)

    def test_flow_rejects_bad_json(self):
        self.assertEqual(self.run_cmd("set", "jira.flow", "[oops")[0], 2)

    def test_reset_puts_default_back(self):
        self.run_cmd("set", "samples.pdf_inputs_keep", "2")
        self.assertEqual(self.run_cmd("reset", "samples.pdf_inputs_keep")[0], 0)
        self.assertEqual(self.run_cmd("get", "samples.pdf_inputs_keep")[1], "5")

    def test_show_marks_changed_settings(self):
        self.run_cmd("set", "samples.pdf_inputs_keep", "2")
        _, out, _ = self.run_cmd("show")
        self.assertIn("samples.pdf_inputs_keep = 2  (changed)", out)
        self.assertIn("flags.monitor_strict = false\n", out + "\n")

    def test_missing_file_reads_defaults(self):
        self.assertEqual(self.run_cmd("get", "samples.pdf_inputs_keep")[1], "5")


if __name__ == "__main__":
    unittest.main()

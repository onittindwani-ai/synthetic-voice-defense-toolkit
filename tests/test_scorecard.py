"""Tests for tools/payment_request_scorecard.py. Offline, standard library only."""
import io
import json
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import payment_request_scorecard as sc  # noqa: E402

REQUESTS = ROOT / "sample-data" / "requests"


def all_no():
    return {qid: False for qid in sc.QUESTION_IDS}


class AssessTest(unittest.TestCase):
    def test_nothing_risky_is_low(self):
        result = sc.assess(all_no())
        self.assertEqual(result["level"], "LOW")
        self.assertEqual(result["score"], 0)

    def test_there_are_12_questions_with_unique_ids(self):
        self.assertEqual(len(sc.QUESTIONS), 12)
        self.assertEqual(len(set(sc.QUESTION_IDS)), 12)

    def test_secrecy_without_second_person_is_always_stop(self):
        answers = all_no()
        answers["secrecy"] = True
        result = sc.assess(answers)
        self.assertEqual(result["level"], "STOP")
        self.assertTrue(result["notes"])

    def test_secrecy_with_all_protections_is_never_below_high(self):
        answers = all_no()
        answers["secrecy"] = True
        answers["callback_done"] = True
        answers["second_person_checked"] = True
        result = sc.assess(answers)
        self.assertEqual(result["level"], "HIGH")

    def test_changed_details_without_callback_is_at_least_high(self):
        answers = all_no()
        answers["changed_details"] = True
        self.assertEqual(sc.assess(answers)["level"], "HIGH")

    def test_changed_details_with_callback_can_be_lower(self):
        answers = all_no()
        answers["changed_details"] = True
        answers["callback_done"] = True
        self.assertIn(sc.assess(answers)["level"], ("LOW", "MEDIUM"))

    def test_protections_cannot_make_score_negative(self):
        answers = all_no()
        answers["callback_done"] = True
        answers["second_person_checked"] = True
        self.assertEqual(sc.assess(answers)["score"], 0)

    def test_medium_band(self):
        answers = all_no()
        answers["urgency"] = True
        self.assertEqual(sc.assess(answers)["level"], "MEDIUM")


class SampleFilesTest(unittest.TestCase):
    def test_there_are_6_sample_requests(self):
        self.assertEqual(len(list(REQUESTS.glob("*.json"))), 6)

    def test_every_sample_gives_the_expected_level(self):
        for path in sorted(REQUESTS.glob("*.json")):
            raw = json.loads(path.read_text(encoding="utf-8"))
            expected = raw["_expected_level"]
            level = sc.assess(sc.clean_answers(raw))["level"]
            self.assertEqual(level, expected, path.name)

    def test_the_reel_scenario_is_stop(self):
        raw = sc.load_answers_file(REQUESTS / "01-secret-deal-wire.json")
        self.assertEqual(sc.assess(sc.clean_answers(raw))["level"], "STOP")


class InputTest(unittest.TestCase):
    def test_missing_answers_are_an_error(self):
        with self.assertRaises(sc.InputError):
            sc.clean_answers({"new_payee": True})

    def test_unknown_id_is_an_error(self):
        raw = all_no()
        raw["not_a_question"] = True
        with self.assertRaises(sc.InputError):
            sc.clean_answers(raw)

    def test_bad_yes_no_is_an_error(self):
        raw = all_no()
        raw["urgency"] = "maybe"
        with self.assertRaises(sc.InputError):
            sc.clean_answers(raw)

    def test_yes_no_words_are_accepted(self):
        raw = {qid: "no" for qid in sc.QUESTION_IDS}
        raw["urgency"] = "YES"
        self.assertTrue(sc.clean_answers(raw)["urgency"])

    def test_underscore_keys_are_notes(self):
        raw = all_no()
        raw["_note"] = "hello"
        self.assertEqual(len(sc.clean_answers(raw)), 12)

    def test_set_override(self):
        raw = sc.apply_overrides(all_no(), ["callback_done=yes"])
        self.assertTrue(sc.clean_answers(raw)["callback_done"])

    def test_bad_set_is_an_error(self):
        with self.assertRaises(sc.InputError):
            sc.apply_overrides({}, ["nonsense"])


class CommandLineTest(unittest.TestCase):
    def run_main(self, argv):
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            code = sc.main(argv)
        return code, out.getvalue(), err.getvalue()

    def test_sample_run(self):
        code, out, _ = self.run_main(["--sample"])
        self.assertEqual(code, 0)
        self.assertIn("RISK LEVEL: STOP", out)
        self.assertIn("Not financial or legal advice", out)

    def test_json_output(self):
        code, out, _ = self.run_main(["--sample", "--json"])
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(out)["level"], "STOP")

    def test_list_questions(self):
        code, out, _ = self.run_main(["--list-questions"])
        self.assertEqual(code, 0)
        self.assertEqual(len(out.strip().splitlines()), 12)

    def test_answers_file_and_override(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "a.json"
            path.write_text(json.dumps(all_no()), encoding="utf-8")
            code, out, _ = self.run_main(["--answers", str(path), "--set", "urgency=yes"])
        self.assertEqual(code, 0)
        self.assertIn("RISK LEVEL: MEDIUM", out)

    def test_bad_file_exits_2(self):
        code, _, err = self.run_main(["--answers", str(ROOT / "no-such-file.json")])
        self.assertEqual(code, 2)
        self.assertIn("file not found", err)

    def test_script_never_waits_for_input_without_a_terminal(self):
        proc = subprocess.run(
            [sys.executable, str(ROOT / "tools" / "payment_request_scorecard.py")],
            stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=20)
        self.assertEqual(proc.returncode, 2)
        self.assertIn("No answers given", proc.stderr)

    def test_help_works(self):
        proc = subprocess.run(
            [sys.executable, str(ROOT / "tools" / "payment_request_scorecard.py"), "--help"],
            capture_output=True, text=True, timeout=20)
        self.assertEqual(proc.returncode, 0)
        self.assertIn("--answers", proc.stdout)


if __name__ == "__main__":
    unittest.main()

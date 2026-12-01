"""Tests that the kit still has exactly the parts the README and the video promise."""
import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import validate_kit as vk  # noqa: E402


def files_in(folder):
    return sorted(p for p in (ROOT / folder).iterdir() if p.is_file() and not p.name.startswith("."))


class CountsTest(unittest.TestCase):
    def test_exactly_12_wire_checks(self):
        self.assertEqual(len(files_in("checks")), 12)

    def test_exactly_8_verification_scripts(self):
        self.assertEqual(len(files_in("verification-scripts")), 8)

    def test_exactly_1_recall_plan(self):
        self.assertEqual(len(files_in("recall-plan")), 1)

    def test_checks_are_numbered_01_to_12(self):
        names = [p.name for p in files_in("checks")]
        for number in range(1, 13):
            self.assertTrue(any(n.startswith("%02d-" % number) for n in names), number)

    def test_scripts_are_numbered_01_to_08(self):
        names = [p.name for p in files_in("verification-scripts")]
        for number in range(1, 9):
            self.assertTrue(any(n.startswith("%02d-" % number) for n in names), number)

    def test_the_three_reel_checks_exist(self):
        names = " ".join(p.name for p in files_in("checks"))
        self.assertIn("01-send-confidential-requests-to-a-second-person", names)
        self.assertIn("02-call-the-payee-on-a-number-you-find-yourself", names)
        self.assertIn("03-ask-your-bank-how-a-wire-recall-works", names)

    def test_readme_names_the_same_counts(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn("12 wire checks", readme)
        self.assertIn("8 verification scripts", readme)
        self.assertIn("recall plan", readme)

    def test_contents_lists_every_counted_file(self):
        contents = (ROOT / "CONTENTS.md").read_text(encoding="utf-8")
        for folder in ("checks", "verification-scripts", "recall-plan"):
            for path in files_in(folder):
                self.assertIn(path.name, contents, path.name)


class SectionsTest(unittest.TestCase):
    def test_every_check_has_required_sections_date_and_source(self):
        self.assertEqual(vk.check_sections(ROOT / "checks", vk.CHECK_SECTIONS, "checks", True), [])

    def test_every_script_has_required_sections(self):
        self.assertEqual(
            vk.check_sections(ROOT / "verification-scripts", vk.SCRIPT_SECTIONS, "verification-scripts", False), [])

    def test_every_check_says_last_verified_on_the_build_date(self):
        for path in files_in("checks"):
            self.assertIn("Last verified: 2026-11-30", path.read_text(encoding="utf-8"), path.name)

    def test_recall_plan_has_a_source_section_and_not_advice_line(self):
        text = (ROOT / "recall-plan" / "recall-plan.md").read_text(encoding="utf-8")
        self.assertIn("## Source and last verified", text)
        self.assertIn("Not financial or legal advice", text)


class HygieneTest(unittest.TestCase):
    def test_validator_finds_no_problems(self):
        self.assertEqual(vk.validate(ROOT), [])

    def test_no_dash_characters_anywhere(self):
        bad = [chr(0x2014), chr(0x2013), chr(0x2012), chr(0x2015)]
        for path in ROOT.rglob("*"):
            if path.is_file() and ".git" not in path.parts and path.suffix in (".md", ".py", ".json", ".csv", ".yml", ""):
                try:
                    text = path.read_text(encoding="utf-8")
                except UnicodeDecodeError:
                    continue
                for ch in bad:
                    self.assertNotIn(ch, text, str(path.relative_to(ROOT)))

    def test_only_allowed_github_link_is_repo_home(self):
        pattern = re.compile(r"https://github\.com/[^\s)>\]]*")
        for path in ROOT.rglob("*.md"):
            for link in pattern.findall(path.read_text(encoding="utf-8")):
                self.assertEqual(link, "https://github.com/onittindwani-ai/synthetic-voice-defense-toolkit", str(path))

    def test_not_advice_line_in_readme_and_every_doc(self):
        paths = [ROOT / "README.md"] + sorted((ROOT / "docs").glob("*.md"))
        self.assertGreaterEqual(len(paths), 8)
        for path in paths:
            text = path.read_text(encoding="utf-8")
            self.assertIn("Not financial or legal advice", text, path.name)

    def test_a_finder_file_does_not_change_the_counts(self):
        import shutil
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            copy = Path(tmp) / "kit"
            shutil.copytree(ROOT, copy, ignore=shutil.ignore_patterns("__pycache__", ".git"))
            (copy / "checks" / ".DS_Store").write_text("x", encoding="utf-8")
            (copy / "verification-scripts" / ".DS_Store").write_text("x", encoding="utf-8")
            (copy / "recall-plan" / ".DS_Store").write_text("x", encoding="utf-8")
            self.assertEqual(vk.validate(copy), [])
            self.assertEqual(vk.count_parts(copy), {"wire_checks": 12, "verification_scripts": 8, "recall_plans": 1})

    def test_case_doc_says_mimic_not_cloned_as_a_fact(self):
        text = (ROOT / "docs" / "the-voice-fraud-case.md").read_text(encoding="utf-8")
        self.assertIn("mimic", text)

    def test_58_percent_is_never_written_as_a_share_of_cases(self):
        banned = re.compile(r"58\s?(%|percent) of (the )?(3,900 )?(cases|incidents)", re.I)
        for path in ROOT.rglob("*.md"):
            for line in path.read_text(encoding="utf-8").splitlines():
                if banned.search(line) and not re.search(r"never|avoid|not a share", line, re.I):
                    self.fail("%s: %s" % (path.relative_to(ROOT), line))

    def test_version_file(self):
        self.assertEqual((ROOT / "VERSION").read_text(encoding="utf-8").strip(), "1.0.0")

    def test_license_is_mit_for_onit_tindwani(self):
        text = (ROOT / "LICENSE").read_text(encoding="utf-8")
        self.assertIn("MIT License", text)
        self.assertIn("Onit Tindwani", text)

    def test_validator_cli_runs(self):
        proc = subprocess.run([sys.executable, str(ROOT / "tools" / "validate_kit.py")],
                              capture_output=True, text=True, timeout=30)
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        self.assertIn("OK: 12 wire checks, 8 verification scripts, 1 recall plan", proc.stdout)


if __name__ == "__main__":
    unittest.main()

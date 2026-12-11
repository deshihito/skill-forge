"""Tests for scripts/check_skill.py. Run: python3 -m unittest discover -s tests"""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

CHECKER = Path(__file__).resolve().parent.parent / "scripts" / "check_skill.py"

SKILL_MD = """# Demo Skill

## Procedure

- Do the thing by type, never by named instance.
- Read [Detail](references/detail.md) for the rest.

## Finding more capabilities

- Search your environment's skill catalogue first.
"""

SKILL_YAML = """name: demo_skill
title: Demo Skill
description: "A demo skill used by the checker tests."
category: "Work and knowledge"
include_in_prompt: false
"""


def run_checker(*args):
    return subprocess.run(
        [sys.executable, str(CHECKER), *args],
        capture_output=True, text=True,
    )


class CheckSkillTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.folder = Path(self.tmp.name) / "demo-skill"
        (self.folder / "references").mkdir(parents=True)
        (self.folder / "SKILL.md").write_text(SKILL_MD, encoding="utf-8")
        (self.folder / "skill.yaml").write_text(SKILL_YAML, encoding="utf-8")
        (self.folder / "references" / "detail.md").write_text("# Detail\n", encoding="utf-8")

    def tearDown(self):
        self.tmp.cleanup()

    def test_valid_skill_passes(self):
        result = run_checker(str(self.folder))
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertIn("OK demo-skill", result.stdout)

    def test_name_mismatch_fails(self):
        (self.folder / "skill.yaml").write_text(
            SKILL_YAML.replace("demo_skill", "other_skill"), encoding="utf-8")
        result = run_checker(str(self.folder))
        self.assertEqual(result.returncode, 1)
        self.assertIn("does not match", result.stdout)

    def test_missing_reference_fails(self):
        (self.folder / "references" / "detail.md").unlink()
        result = run_checker(str(self.folder))
        self.assertEqual(result.returncode, 1)
        self.assertIn("linked reference missing", result.stdout)

    def test_secret_shaped_value_fails(self):
        fake = "sk-" + "a" * 24
        (self.folder / "references" / "detail.md").write_text(fake + "\n", encoding="utf-8")
        result = run_checker(str(self.folder))
        self.assertEqual(result.returncode, 1)
        self.assertIn("secret shaped value", result.stdout)

    def test_secret_in_script_fails(self):
        fake = "sk-" + "b" * 24
        (self.folder / "helper.py").write_text(f'VALUE = "{fake}"\n', encoding="utf-8")
        result = run_checker(str(self.folder))
        self.assertEqual(result.returncode, 1)
        self.assertIn("secret shaped value in helper.py", result.stdout)

    def test_banned_name_in_rule_fails_but_example_passes(self):
        (self.folder / "banned-names.txt").write_text("AcmeCorp\n", encoding="utf-8")
        (self.folder / "SKILL.md").write_text(
            SKILL_MD.replace("Do the thing", "Do the AcmeCorp thing"), encoding="utf-8")
        result = run_checker(str(self.folder))
        self.assertEqual(result.returncode, 1)
        self.assertIn("banned instance name 'AcmeCorp'", result.stdout)

        (self.folder / "SKILL.md").write_text(
            SKILL_MD + "\n## Example\n\n- AcmeCorp items sort first.\n", encoding="utf-8")
        result = run_checker(str(self.folder))
        self.assertEqual(result.returncode, 0, result.stdout)

    def test_missing_banned_names_file_fails(self):
        result = run_checker(str(self.folder), "--banned-names", str(self.folder / "nope.txt"))
        self.assertEqual(result.returncode, 1)
        self.assertIn("banned names file not found", result.stdout)

    def test_banned_names_flag_without_value_prints_usage(self):
        result = run_checker(str(self.folder), "--banned-names")
        self.assertEqual(result.returncode, 2)
        self.assertIn("usage:", result.stdout)
        self.assertNotIn("Traceback", result.stderr)


if __name__ == "__main__":
    unittest.main()

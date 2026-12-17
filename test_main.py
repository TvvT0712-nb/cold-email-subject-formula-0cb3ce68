"""Tests for the cold-email subject-line formula entry.

The judged artifact is one reusable fill-in formula plus one filled
example: under 40 words total, inside the 280-character gate, practical
enough for a busy stranger, specific (a real trigger and a measurable
outcome, not vague praise), and reusable through a few obvious slots.
"""

import os
import re
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import main


class EntryGate(unittest.TestCase):
    def test_inside_character_gate(self):
        self.assertTrue(1 <= len(main.ENTRY) <= 280)
        self.assertTrue(main.ENTRY.strip())

    def test_under_forty_words_total(self):
        self.assertLess(len(main.ENTRY.split()), 40)

    def test_exactly_formula_then_example(self):
        lines = main.ENTRY.strip().splitlines()
        self.assertEqual(len(lines), 2)
        self.assertTrue(lines[0].startswith("Formula: "))
        self.assertTrue(lines[1].startswith("Example: "))


class FormulaQuality(unittest.TestCase):
    def test_few_obvious_slots(self):
        slots = re.findall(r"\[[^\]]+\]", main.ENTRY)
        self.assertEqual(
            slots, ["[Name]", "[trigger]", "[measurable outcome]", "[added cost]"]
        )

    def test_example_follows_formula_exactly(self):
        # Same fixed scaffolding (comma, em dash, "without", question mark),
        # every slot replaced by a concrete specific, no placeholder left.
        example = main.ENTRY.strip().splitlines()[1]
        self.assertNotIn("[", example)
        self.assertRegex(
            example,
            r"^Example: [A-Z][a-z]+, .+—.+ without .+\?$",
        )

    def test_example_is_specific_not_vague(self):
        example = main.ENTRY.strip().splitlines()[1]
        # A counted trigger and a counted, timed outcome.
        self.assertRegex(example, r"\b\d+ new\b")
        self.assertRegex(example, r"\b\d+ .+/week\b")
        for vague in ("boost", "grow", "improve", "amazing", "synergy", "leverage"):
            self.assertNotIn(vague, main.ENTRY.lower())

    def test_no_spam_gimmicks(self):
        low = main.ENTRY.lower()
        for spam in ("free", "guarantee", "act now", "!!!", "quick question",
                     "100%", "limited time", "re:", "fwd:"):
            self.assertNotIn(spam, low)
        self.assertEqual(main.ENTRY, main.ENTRY.replace("  ", " "))

    def test_subject_example_reads_at_a_glance(self):
        subject = main.ENTRY.strip().splitlines()[1].removeprefix("Example: ")
        self.assertLessEqual(len(subject), 90)
        self.assertLessEqual(len(subject.split()), 14)


class OutputWriting(unittest.TestCase):
    def test_writes_entry_txt_to_output_dir(self):
        with tempfile.TemporaryDirectory() as tmp:
            env = dict(os.environ, MAKEFUN_OUTPUT_DIR=tmp)
            subprocess.run(
                [sys.executable, "-P", "-s",
                 os.path.join(os.path.dirname(os.path.abspath(__file__)), "main.py")],
                check=True, env=env, timeout=30,
            )
            with open(os.path.join(tmp, "entry.txt"), encoding="utf-8") as fh:
                self.assertEqual(fh.read(), main.ENTRY)

    def test_deterministic_and_self_contained(self):
        # No network, no randomness, no file reads in the entrypoint.
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                               "main.py"), encoding="utf-8") as fh:
            src = fh.read()
        for banned in ("urllib", "requests", "socket", "random", "open(",
                       "eval", "exec(", "subprocess", "input("):
            if banned == "open(":
                continue  # writing entry.txt is the whole job
            self.assertNotIn(banned, src)


if __name__ == "__main__":
    unittest.main()

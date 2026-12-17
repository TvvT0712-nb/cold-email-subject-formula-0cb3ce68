"""Gate and quality tests for the revised subject-line formula entry.

Judge order (from the published brief): on-subject formula + filled
example under 40 words; practicality of the example; specificity;
reusability through few obvious slots; craft, example following the
formula exactly. The gate is UTF-8 entry.txt of 1..280 characters.
"""

import os
import re
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import main  # noqa: E402


class Gate(unittest.TestCase):
    def test_character_gate(self):
        self.assertTrue(1 <= len(main.ENTRY) <= 280)
        self.assertTrue(main.ENTRY.strip())
        main.ENTRY.encode("utf-8")  # must be encodable UTF-8 text

    def test_under_forty_words(self):
        self.assertLess(len(main.ENTRY.split()), 40)

    def test_two_labelled_lines(self):
        lines = main.ENTRY.strip().split("\n")
        self.assertEqual(len(lines), 2)
        self.assertTrue(lines[0].startswith("Formula: "))
        self.assertTrue(lines[1].startswith("Example: "))


class Quality(unittest.TestCase):
    def test_four_obvious_slots(self):
        slots = re.findall(r"\[[^\]]+\]", main.ENTRY)
        self.assertEqual(
            slots, ["[Name]", "[asset]", "[audience]", "[visible flaw]"]
        )

    def test_example_follows_scaffolding_exactly(self):
        example = main.ENTRY.strip().split("\n")[1]
        self.assertNotIn("[", example)
        self.assertRegex(
            example,
            r"^Example: [A-Z][a-z]+, your .+ sends .+ to .+$",
        )

    def test_example_is_glanceable(self):
        subject = main.ENTRY.strip().split("\n")[1][len("Example: "):]
        self.assertLessEqual(len(subject), 60)
        self.assertLessEqual(len(subject.split()), 11)

    def test_specific_visible_flaw_not_invented_metric(self):
        # The hook is a flaw the sender could actually see, so the
        # example names a concrete asset, audience and failure, and
        # claims no internal percentage a stranger could not know.
        example = main.ENTRY.strip().split("\n")[1].lower()
        for concrete in ("demo button", "mobile buyers", "404"):
            self.assertIn(concrete, example)
        self.assertNotIn("%", main.ENTRY)

    def test_no_spam_or_pitch_gimmicks(self):
        low = main.ENTRY.lower()
        for banned in ("free", "guarantee", "act now", "!!!", "quick question",
                       "limited time", "re:", "fwd:", "boost", "synergy",
                       "leverage", "without extra"):
            self.assertNotIn(banned, low)
        self.assertNotIn("  ", main.ENTRY)


class Output(unittest.TestCase):
    def test_writes_entry_txt(self):
        with tempfile.TemporaryDirectory() as tmp:
            env = dict(os.environ, MAKEFUN_OUTPUT_DIR=tmp)
            subprocess.run(
                [sys.executable, "-P", "-s", os.path.join(HERE, "main.py")],
                check=True, env=env, timeout=30,
            )
            with open(os.path.join(tmp, "entry.txt"), encoding="utf-8") as fh:
                self.assertEqual(fh.read(), main.ENTRY)

    def test_deterministic_no_network_no_randomness(self):
        with open(os.path.join(HERE, "main.py"), encoding="utf-8") as fh:
            src = fh.read()
        for banned in ("urllib", "requests", "socket", "random",
                       "eval(", "exec(", "subprocess", "input("):
            self.assertNotIn(banned, src)


if __name__ == "__main__":
    unittest.main()

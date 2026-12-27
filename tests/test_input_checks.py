"""Run whole scripts with typed answers, the way a person would."""

import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def run(script, *answers):
    return subprocess.run([sys.executable, str(ROOT / script)], input="\n".join(answers) + "\n",
                          capture_output=True, text=True, check=False)


class TestBmi(unittest.TestCase):
    def test_normal_person(self):
        result = run("question_23.py", "70", "1.75")
        self.assertIn("Your BMI is: 22.86", result.stdout)
        self.assertIn("Normal", result.stdout)

    def test_height_in_cm_or_zero_is_refused(self):
        for height in ("170", "0", "-1.7"):
            with self.subTest(height=height):
                result = run("question_23.py", "70", height)
                self.assertIn("height must be in meters", result.stderr)
                self.assertNotIn("BMI", result.stdout)


class TestRemoval(unittest.TestCase):
    def test_removes_a_letter_everywhere(self):
        self.assertIn("result :cbbge", run("removal_of_string.py", "cabbage", "a").stdout)

    def test_removes_a_whole_word(self):
        self.assertIn("result :cbage", run("removal_of_string.py", "cabbage", "ab").stdout)


if __name__ == "__main__":
    unittest.main()

import contextlib
import io
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import question_30 as q


def quiet(fn, *args):
    with contextlib.redirect_stdout(io.StringIO()) as out:
        value = fn(*args)
    return value, out.getvalue()


class TestSeries(unittest.TestCase):
    def test_terms(self):
        self.assertEqual([q.term(k, 2) for k in range(5)], [1, 2, -8, 24, -64])

    def test_hand_checked_sum(self):
        # 1 + 2 - 8 + 24 - 64, the same answer as bds-semester2-practicals/thirty.png
        self.assertEqual(quiet(q.sum_for_else, 2, 4)[0], -45)

    def test_both_loops_agree(self):
        for x in (0, 1, -1, 0.5, 3):
            for n in (1, 2, 7):
                self.assertEqual(quiet(q.sum_for_else, x, n)[0], quiet(q.sum_while_else, x, n)[0])

    def test_else_runs_when_not_broken(self):
        self.assertIn("finished all", quiet(q.sum_for_else, 2, 4)[1])
        self.assertIn("finished all", quiet(q.sum_while_else, 2, 4)[1])

    def test_break_skips_else(self):
        _, text = quiet(q.sum_for_else, 50, 30)
        self.assertIn("stopped at term", text)
        self.assertNotIn("finished all", text)


if __name__ == "__main__":
    unittest.main()

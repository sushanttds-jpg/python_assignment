import sys
import unittest
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from question_26 import bs_to_ad

KNOWN = {  # checked with the nepali-datetime package
    (2035, 8, 17): date(1978, 12, 2),
    (2046, 12, 26): date(1990, 4, 8),
    (2063, 1, 11): date(2006, 4, 24),
    (2072, 1, 12): date(2015, 4, 25),
    (2072, 6, 3): date(2015, 9, 20),
    (2081, 1, 1): date(2024, 4, 13),
    (2083, 9, 7): date(2026, 12, 22),
}


class TestBsToAd(unittest.TestCase):
    def test_known_dates_within_one_day(self):
        for bs, ad in KNOWN.items():
            with self.subTest(bs=bs):
                self.assertLessEqual(abs((bs_to_ad(*bs) - ad).days), 1)

    def test_bad_month_or_day_is_rejected(self):
        for bad in [(2080, 13, 1), (2080, 0, 1), (2080, 1, 33)]:
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                bs_to_ad(*bad)


if __name__ == "__main__":
    unittest.main()

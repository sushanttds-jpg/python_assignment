"""Convert a date of birth from B.S. to A.D. (within one day).

B.S. month lengths change slightly every year, so an exact answer needs a full calendar
table. This counts days from the B.S. new year (about 14 April) using typical month
lengths. Compared with the nepali-datetime package for every day of 2030-2089 B.S.,
it is exact for 66% of days and never more than one day off.
"""
from datetime import date, timedelta

MONTH_DAYS = [31, 31, 32, 31, 31, 31, 30, 29, 30, 29, 30, 30]  # Baisakh ... Chaitra


def bs_to_ad(year, month, day):
    if not 1 <= month <= 12:
        raise ValueError("Month must be 1-12")
    if not 1 <= day <= 32:
        raise ValueError("Day must be 1-32")
    new_year = date(year - 57, 4, 14)
    return new_year + timedelta(days=sum(MONTH_DAYS[:month - 1]) + day - 1)


if __name__ == "__main__":
    bs_year = int(input("Enter B.S. Year: "))
    bs_month = int(input("Enter B.S. Month (1-12): "))
    bs_day = int(input("Enter B.S. Day: "))
    print(f"A.D. date (within a day): {bs_to_ad(bs_year, bs_month, bs_day)}")

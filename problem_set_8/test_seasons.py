from seasons import minutes_between
from datetime import date

def test_two_years():
    start = date(2020, 1, 1)
    end = date(2022, 1, 1)
    # 732 days * 1440 = 1,052,480 minutes
    assert minutes_between(start, end) == "One million fifty two thousand four hundred eighty minutes"

def test_leap_year_span():
    start = date(2020, 6, 1)
    end = date(2032, 1, 1)
    # 4230 days * 1440 = 6,091,200 minutes
    assert minutes_between(start, end) == "Six million ninety one thousand two hundred minutes"

def test_six_years():
    start = date(2015, 1, 1)
    end = date(2021, 1, 1)
    # 2192 days * 1440 = 3,157,440 minutes
    assert minutes_between(start, end) == "Three million one hundred fifty seven thousand four hundred forty minutes"

def test_one_day():
    start = date(2025, 10, 4)
    end = date(2025, 10, 5)
    # 1 day = 1440 minutes
    assert minutes_between(start, end) == "One thousand four hundred forty minutes"

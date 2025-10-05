import pytest
from fuel import convert, gauge

# Tests for convert
def test_convert_valid():
    assert convert("1/4") == 25
    assert convert("3/4") == 75
    assert convert("1/1") == 100
    assert convert("0/1") == 0

def test_convert_zero_division():
    with pytest.raises(ZeroDivisionError):
        convert("1/0")

def test_convert_invalid_value():
    with pytest.raises(ValueError):
        convert("2/1")  # x > y
    with pytest.raises(ValueError):
        convert("three/four")  # non-integer
    with pytest.raises(ValueError):
        convert("1.5/4")  # float numerator
    with pytest.raises(ValueError):
        convert("3/5.5")  # float denominator
    with pytest.raises(ValueError):
        convert("5-10")  # malformed
    with pytest.raises(ValueError):
        convert("-1/4")  # negative numerator

# Tests for gauge
def test_gauge_extremes():
    assert gauge(0) == "E"
    assert gauge(1) == "E"
    assert gauge(99) == "F"
    assert gauge(100) == "F"

def test_gauge_middle():
    assert gauge(50) == "50%"
    assert gauge(75) == "75%"

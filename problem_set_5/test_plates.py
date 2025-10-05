from plates import is_valid

def test_valid_plate():
    assert is_valid("CS50") == True

def test_too_short():
    assert is_valid("C") == False

def test_too_long():
    assert is_valid("CS50XYZ") == False

def test_starts_with_number():
    assert is_valid("1S50") == False

def test_zero_in_middle():
    assert is_valid("CS05") == False

def test_letter_after_number():
    assert is_valid("CS50A") == False

def test_punctuation():
    assert is_valid("CS.50") == False
    assert is_valid("CS 50") == False
    assert is_valid("CS!50") == False

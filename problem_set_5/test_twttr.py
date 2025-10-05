from twttr import shorten

def test_lowercase_vowels():
    assert shorten("twitter") == "twttr"

def test_uppercase_vowels():
    assert shorten("TWITTER") == "TWTTR"

def test_mixed_case():
    assert shorten("TwItTeR") == "TwtTR"

def test_no_vowels():
    assert shorten("rhythm") == "rhythm"

def test_only_vowels():
    assert shorten("aeiouAEIOU") == ""

def test_numbers_and_symbols():
    assert shorten("123!@#") == "123!@#"

def test_sentence():
    assert shorten("Hello, World!") == "Hll, Wrld!"

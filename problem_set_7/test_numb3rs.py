from numb3rs import validate

def test_valid_addresses():
    assert validate("127.0.0.1") == True
    assert validate("255.255.255.255") == True
    assert validate("192.168.1.1") == True

def test_invalid_numbers():
    assert validate("275.3.6.28") == False
    assert validate("256.100.100.100") == False
    assert validate("1.2.3.1000") == False

def test_invalid_format():
    assert validate("192.168.001.1") == False  # leading zero
    assert validate("cat") == False
    assert validate("1.2.3") == False
    assert validate("1.2.3.4.5") == False
    assert validate("1.2.3.04") == False  # leading zero

def test_non_numeric():
    assert validate("a.b.c.d") == False
    assert validate("1.two.3.4") == False

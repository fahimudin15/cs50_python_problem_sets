from bank import value

def test_hello_exact():
    assert value("hello") == 0

def test_hello_case():
    assert value("Hello") == 0
    assert value("HELLO there") == 0

def test_h_not_hello():
    assert value("hi") == 20
    assert value("hey") == 20
    assert value("howdy") == 20

def test_not_h():
    assert value("good morning") == 100
    assert value("yo") == 100
    assert value("what's up") == 100

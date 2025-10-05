from um import count

def test_single_um():
    assert count("hello, um, world") == 1
    assert count("Um, thanks for the album.") == 1

def test_multiple_ums():
    assert count("Um, thanks, um...") == 2
    assert count("um um um") == 3

def test_no_um():
    assert count("yummy") == 0
    assert count("umbrella") == 0
    assert count("I’m unsure") == 0

def test_punctuation():
    assert count("um?") == 1
    assert count("Um!") == 1
    assert count("...um...") == 1

def test_case_insensitivity():
    assert count("UM um Um uM") == 4

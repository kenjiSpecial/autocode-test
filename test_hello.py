from hello import greet, add, is_positive

def test_greet():
    assert greet("World") == "Hello, World"

def test_add():
    assert add(1, 2) == 3

def test_is_positive():
    assert is_positive(1) == True
    assert is_positive(0) == False
    assert is_positive(-1) == False

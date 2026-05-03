from hello import greet, add, multiply

def test_greet():
    assert greet("World") == "Hello, World"

def test_add():
    assert add(1, 2) == 3

def test_multiply():
    assert multiply(3, 4) == 12

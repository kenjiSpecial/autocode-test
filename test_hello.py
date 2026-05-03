from hello import greet, add, uppercase

def test_greet():
    assert greet("World") == "Hello, World"

def test_add():
    assert add(1, 2) == 3

def test_uppercase():
    assert uppercase("hello") == "HELLO"
    assert uppercase("Hello World") == "HELLO WORLD"
    assert uppercase("123") == "123"

from hello import greet, add, capitalize

def test_greet():
    assert greet("World") == "Hello, World"

def test_add():
    assert add(1, 2) == 3

def test_capitalize():
    assert capitalize("hello") == "Hello"
    assert capitalize("Hello") == "Hello"
    assert capitalize("") == ""
    assert capitalize("a") == "A"

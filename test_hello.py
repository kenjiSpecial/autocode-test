from hello import greet, add, farewell

def test_greet():
    assert greet("World") == "Hello, World"

def test_add():
    assert add(1, 2) == 3

def test_farewell():
    assert farewell("World") == "Goodbye, World"

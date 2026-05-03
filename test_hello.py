from hello import greet, add, goodbye

def test_greet():
    assert greet("World") == "Hello, World"

def test_add():
    assert add(1, 2) == 3

def test_goodbye():
    assert goodbye("World") == "Goodbye, World"

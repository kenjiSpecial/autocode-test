def greet(name):
    return "Hello, " + name

def add(a, b):
    return a + b

def capitalize(s):
    return s[0].upper() + s[1:] if s else s

if __name__ == "__main__":
    print(greet("World"))

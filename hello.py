def greet(name):
    return f"Hello, {name}!"

def add(a,b):
    return a + b

def minus(a,b):
    return a - b

if __name__ == "__main__":
    message = greet("World")
    print(message)
    
    resulta = add(4,6)
    print(f"4+6={resulta}")
    
    resultm = minus(4,6)
    print(f"4-6={resultm}")
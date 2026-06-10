from functools import wraps

def myDecorator(func):
    wraps(func)
    def wrapper(*args, **kwargs):
        print(f"calling {func.__name__}")
        result = func(*args, **kwargs)
        print(f"finished calling {func.__name__}")
        return result
    return wrapper

@myDecorator
def greet(name):
    print(f"hello {name}")

greet("Yash")
# This is a decorator Function
def decorator(func):
    def wrapper():
        print("Assalamu Alaikum!")
        func()
        print("Allah Hafiz!")
    return wrapper()

@decorator
def greet():
    print("My name is M. Nadeem!")
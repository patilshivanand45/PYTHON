# Q. Create a decorator named decorator that prints a message before and after executing the add() function. Use @decorator syntax.
def decorator(func):
    def wrapper(a,b):
        print("This is a Addition Function...")
        func(a,b)
        print("Thank You...")
    return wrapper

@decorator
def add(a,b):
    print(f"Sum is : {a+b}")

add(12,23)
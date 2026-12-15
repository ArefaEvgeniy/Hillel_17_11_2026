def decorator(func):
    def wrapper():
        print("---Start decorator---")
        func()
        print("---End decorator---")
    return wrapper


@decorator  # func = decorator(func)
def func():
    print("I am alone function")


...
func()
...
print()
func()
...

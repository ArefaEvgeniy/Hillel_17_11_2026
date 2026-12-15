def decorator(func):
    def wrapper(*args, **kwargs):
        print("---Start decorator---")
        res = func(*args)
        print("---End decorator---")
        return res
    return wrapper


@decorator  # func = decorator(func)
def func_1():
    print("I am alone function")


@decorator
def func_2(a, b):
    print(f"Sum: {a + b}")


@decorator
def func_3(a, b):
    return a + b


...
func_1()
...
print()
func_2(34, 56)
...
print()
print(func_3(34, 56))
...

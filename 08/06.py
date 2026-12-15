def decor(mes=""):
    def decorator(func):
        def wrapper(*args, **kwargs):
            print(f"{mes}---Start decorator---")
            res = func(*args)
            print(f"{mes}---End decorator---")
            return res
        return wrapper
    return decorator


@decor("RRR")  # func = decor("RRR")(func)
def func_1():
    print("I am alone function")


@decor()
def func_2(a, b):
    print(f"Sum: {a + b}")


@decor("TTT")
def func_3(a, b):
    return a + b


...
print(func_1)
func_1()
...
print()
func_2(34, 56)
...
print()
print(func_3(34, 56))
...

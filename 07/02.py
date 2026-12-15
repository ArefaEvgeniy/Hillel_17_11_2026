def func(name, age):
    print(f"Hello, {name}! You are {age} years old.")


l_func = lambda name, age: print(f"Hello, {name}! You are {age} years old.")

func("Alice", 30)
l_func("Bob", 25)

def func(a, c, *args):
    print(f"a: {a}")
    print(f"b: {c}")
    print(f"args: {args}")
    print("---------")


a = 10
b = 20
c = 30
d = 40
func(d, a, c, 100)
func(1, 2, 4)
func(2, 4)
func(d, a, c, 100, 66, -998, 34, "hello", [1, 2, 3], {"name": "Bob"})

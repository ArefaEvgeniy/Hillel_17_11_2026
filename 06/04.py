def func(a, c, b=1, d=0):
    print(f"a: {a}")
    print(f"b: {b}")
    print(f"c: {c}")
    print(f"d: {d}")
    print("---------")


a = 10
b = 20
c = 30
d = 40
func(d, a, c, 100)
func(1, 2, 4)
func(2, 4)

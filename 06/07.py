def func(a, c, b, d):
    print(f"a: {a}")
    print(f"b: {b}")
    print(f"c: {c}")
    print(f"d: {d}")
    print("---------")


nunber_1 = 10
nunber_2 = 20
nunber_3 = 30
nunber_4 = 40
func(d=nunber_4, a=nunber_1, c=nunber_3, b=100)
func(b=100, c=nunber_3, a=nunber_1, d=nunber_4)
func(45, 34, b=nunber_2, d=nunber_4)
func(45, 34, d=nunber_4, b=nunber_2)

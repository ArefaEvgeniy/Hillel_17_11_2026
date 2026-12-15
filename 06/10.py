def func(a, c, b=1, d=0):
    print(f"a: {a}")
    print(f"b: {b}")
    print(f"c: {c}")
    print(f"d: {d}")
    print("---------")


res_1 = [45, 34, 100, 200]
res_2 = [45, 34, 100]
res_3 = [100, 200]
res_4 = [45, 34, 100, 200, 788]

func(*res_1)  # func(45, 34, 100, 200)
func(*res_2)  # func(45, 34, 100)
func(*res_3)  # func(100, 200)
# func(*res_4)  # func(45, 34, 100, 200, 788)

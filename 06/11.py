def func(a, c, b=1, d=0):
    print(f"a: {a}")
    print(f"b: {b}")
    print(f"c: {c}")
    print(f"d: {d}")
    print("---------")


res_1 = {"a": 45, "c": 34, "b": 100, "d": 200}
res_2 = {"a": 45, "c": 34, "b": 100}
res_3 = {"a": 45, "c": 34, "r": 100}


func(**res_1)  # func(a=45, c=34, b=100, d=200)
func(**res_2)  # func(a=45, c=34, b=100)
func(**res_3)  # func(a=45, c=34, r=100)

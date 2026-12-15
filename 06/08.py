def func(a, c, **kwargs):
    print(f"a: {a}")
    print(f"c: {c}")
    print(f"kwargs: {kwargs}")
    print(kwargs.get('rrrr'))
    my_dict = {"r": 55, **kwargs}
    # my_dict.update(kwargs)
    print(my_dict)
    print("---------")


nunber_1 = 10
nunber_2 = 20
nunber_3 = 30
nunber_4 = 40
func(56, 5666, d=nunber_4, b=100, t=34, rr="FFF")

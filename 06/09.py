def func(a, b, *args, d, **kwargs):
    print(f"args: {args}")
    print(f"kwargs: {kwargs}")
    print("---------")


func(45, 55, d=88)
func(56, 5666, 777, 58, d=40, r=100, t=34, rr="FFF")
func(56, 5666, 777, 58, d=99)
func(1, 2, d=40, tt=100, t=34, rr="FFF")

def func(a):
    if a == 0:
        return 1
    elif a < 0:
        return -1
    else:
        return a**2


func_2 = lambda a: 1 if a == 0 else (-1 if a < 0 else a**2)

print(func(-5))
print(func_2(-5))

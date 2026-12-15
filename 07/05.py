my_list = [56, -98, 0, 345, -23, 0, 12, -45, 67, 0]


def func(n):
    if n > 0:
        return n ** 2
    else:
        return n * 2


print(list(map(func, my_list)))
print(list(map(lambda n: n ** 2 if n > 0 else n * 2, my_list)))

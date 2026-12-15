my_list = [56, -98, 0, 345, -23, 0, 12, -45, 67, 0]


def func(n):
    return n > 0


print(list(filter(func, my_list)))
print(list(filter(lambda n: n > 0, my_list)))

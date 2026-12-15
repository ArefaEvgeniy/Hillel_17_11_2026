def outer_func(x):
    def inner_func(y):
        return x + y

    return inner_func


def func_2(f):
    r = f(55)
    print(r)


res = outer_func(10)
output = res(5)
print(output)
func_2(res)

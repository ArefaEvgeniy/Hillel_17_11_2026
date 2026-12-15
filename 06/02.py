def my_func(a, b, c):
    result = (a + b)**2 - c
    print(result)


print(my_func)
ss = my_func
a = 10
b = 45
c = 56
my_func(a, b, c)
...
z = 5
a = 10
ss(z, a, 100)
pass
a = 88
ss(12, 9, a)

name = "Bob"


def func_1():
    # global name
    name = "Alice"
    print(name)


def func_2(name):
    print(name)


def func_3():
    def inner_func():
        def inner_func_2():
            nonlocal name
            name = "Eve"
            print(name)

        name = "Frank"
        print("before name 2:", name)
        inner_func_2()
        print("before name 2:", name)

    name = "Charlie"
    print("before name:", name)
    inner_func()
    print("after name:", name)


func_1()
func_2("David")
func_3()
print("Global name:", name)

ab = print
print = 11

ab("print is now:", print)

d = [1, 2, 3, 4, 5]
f = d
del d

ab("f is still accessible:", f)

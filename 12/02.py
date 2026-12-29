class MyClass(object):
    total = 0

    def __init__(self, name):
        self.name = name

    def __len__(self):
        return MyClass.total

    def __str__(self):
        res = super().__str__()
        res += f" with name: {self.name}"
        return res

    @staticmethod
    def greet(a, b):
        return f"Hello, world! {a} and {b}"

    def greet_2(self, a, b="default"):
        return f"Hello, {self.name}! {a} and {b}"

    def _func(self):
        return "This is a private method"

    def __func(self):
        return "This is a super private method"

    def func(self):
        if self.name == "Alice":
            return self.__func()
        else:
            return "This is a public method"


print(MyClass.greet(34, 56))
a = MyClass("Alice")
print(a.greet(66, 77))
print(a.greet_2(66, 77))
print(a.greet_2(100))

print(MyClass.__mro__)

print(len("edrff"))
print(len([5, 44, [1, 4, 5]]))
print(len(a))
print(a)
print(a._func())
# print(a._MyClass__func())
print(a.func())
a.name = "Bob"
print(a.func())

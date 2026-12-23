class MyStr(str):
    def __sub__(self, other):
        if not isinstance(other, str):
            return NotImplemented
        return self.replace(other, "")


a = MyStr("Hello World")
b = MyStr("World")

print(a + b)
print(a - b)

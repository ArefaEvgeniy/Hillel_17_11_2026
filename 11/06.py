class MyClass:
    def __init__(self, value):
        self.value = value

    @staticmethod
    def hipotinuza(x, y):
        return (x ** 2 + y ** 2) ** 0.5


obj_1 = MyClass(10)
print(obj_1.hipotinuza(3, 4))
print(MyClass.hipotinuza(6, 8))

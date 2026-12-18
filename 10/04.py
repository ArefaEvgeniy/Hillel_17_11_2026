class Person:
    def __init__(self, name, age, weight):
        self.name = name
        self._age = age
        self.__weight = weight

    def get_age(self):
        if self._age < 18:
            return self._age + 1
        elif self._age >= 40:
            return self._age - 5
        else:
            return self._age

    def get_weight(self):
        return self.__weight


obj_1 = Person("Alice", 50, 65)
print(f"Name: {obj_1.name}, Age: {obj_1._age}, Weight: {obj_1._Person__weight}")
print(f"Name: {obj_1.name}, Age: {obj_1.get_age()}, Weight: {obj_1._Person__weight}")

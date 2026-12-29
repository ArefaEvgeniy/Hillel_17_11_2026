from abc import ABC, abstractmethod


class Animal(ABC):
    def __init__(self, name, age):
        self.name = name
        self.age = age

    @abstractmethod
    def go(self):
        ...

    def get_age(self):
        return self.age

    def set_age(self, age):
        self.age = age


class Dog(Animal):
    def bark(self):
        return f"{self.name} says Woof!"

    def go(self):
        return f"Dog is going for a walk!"


class Cat(Animal):
    def meow(self):
        return f"{self.name} says Meow!"

    def go(self):
        return f"Cat is going for a walk!"


a = Cat("Whiskers", 3)
print(a.meow())
print(a.go())

# b = Animal("Generic Animal", 5)
# print(b.get_age())

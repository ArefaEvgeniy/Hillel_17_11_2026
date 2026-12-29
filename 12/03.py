class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def bark(self):
        return f"{self.name} says Woof!"

    def go(self):
        return f"{self.name} is going for a walk!"

    def get_age(self):
        return self.age

    def set_age(self, age):
        self.age = age


class Cat(Dog):

    def meow(self):
        return f"{self.name} says Meow!"

    def bark(self):
        raise NotImplementedError("Cats cannot bark!")

class Animal:
    def __init__(self, name):
        self.name = name

    def go(self):
        print(f"{self.name} is going")


class Dog(Animal):

    def say(self):
        print(f"{self.name} is barking")

    def bark(self):
        print(f"{self.name} is barking loudly")


class Dolphin(Animal):

    def say(self):
        print(f"{self.name} is clicking")

    def go(self):
        print(f"{self.name} is swimming")


class Monster(Dolphin, Dog):
    pass


obj_1 = Monster("Monster")
obj_1.go()
obj_1.say()
obj_1.bark()

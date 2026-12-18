# class Dog(object):
class Dog:
    legs = 4
    tail = True

    def say(self):
        print("Woof!")

    def go(self):
        for item in self.legs:
            print(f"{item} legs")


dog_1 = Dog()
dog_1.say()
print(f"1: {dog_1.legs} legs")

dog_2 = Dog()
dog_2.legs = 3
print(f"2: {dog_2.legs} legs")

Dog.legs = 5
dog_3 = Dog()
print("----------")
print(f"1: {dog_1.legs} legs")
print(f"2: {dog_2.legs} legs")
print(f"3: {dog_3.legs} legs")
dog_3.name = "Buddy"

print("----------")
print(dog_1.__dict__)
print(dog_2.__dict__)
print(dog_3.__dict__)
# a = "Hello"
# print(a.title())

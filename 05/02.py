import random


my_list = ["Red", "Green", "Blue", "Yellow", "Purple", "Orange", "Pink", "Brown", "Black", "White"]

number = random.randint(1, 100)
print(f"Random number generated: {number}")
print(random.random())
print(random.choice(my_list))
print(random.choices(my_list, k=3))
print(random.shuffle(my_list))
print(my_list)

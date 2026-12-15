age = input("Please enter your age: ")
if not age.isdigit() or int(age) <= 0:
    print("Invalid age. Please enter a valid positive integer.")
elif int(age) <= 5:
    print("Milk")
elif int(age) < 18:
    print("Orange Juice")
elif int(age) < 60:
    print("Beer")
elif int(age) < 120:
    print("Tea")
else:
    print("Invalid age. Please enter a valid age between 0 and 120.")

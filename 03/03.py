while True:
    age = input("Enter your age: ")
    if age.isdigit() and 0 < int(age) <= 100:
        break

    print("Invalid input. Please enter a valid age between 1 and 100.")

print(f"Your age is: {age}")

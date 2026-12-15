a = 150
result = None


if a == 0:
    print("a is equal to 0")
    result = "a is equal to 0"
    a += 10
if a < 0:
    print("a is less than 0")
    result = "a is less than 0"
    a += 10
if a > 100:
    print("a is greater than 100")
    result = "a is greater than 100"
    a -= 100
if a > 50:
    print("a is greater than 50")
    result = "a is greater than 50"
    # a = a - 10
    a -= 10
else:
    print("a is equal to 50")
    result = "a is equal to 50"
    a += 100

print("result:", result)
print("Value of a after the if block:", a)

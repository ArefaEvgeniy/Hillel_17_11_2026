a = 100
result = None

if a > 50:
    print("a is greater than 50")
    result = "a is greater than 50"
    # a = a - 10
    a -= 10
else:
    print("a is less than or equal to 50")
    result = "a is less than or equal to 50"
    a += 10

print("result:", result)
print("Value of a after the if block:", a)

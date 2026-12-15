a = "Hello, World!"

for item in a:
    a = a + "!"
    if item == "o":
        continue
    print(item.upper())
else:
    print("Loop completed without break")

print("END")

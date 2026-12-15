print(12, 45, "Hello", 56, 78, sep="", end=" ")
print("World", "Python")
print("EEEE", sep="*")
with open("test.txt", "w") as f:
    print(12, 45, "Hello", 56, 78, sep="-", file=f)

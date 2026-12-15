a = "  eygen@gmail@.com@ "
print(id(a))
print(a.count("@"))
print(a.index("ai"))
print(a.strip("@y e"))
print(a.replace("gmail", "image"))
print(a)
print(id(a))
a = a.replace("gmail", "image")
print(id(a))
print(a)
print(a.upper())
print(a.title())
print(a.strip().capitalize().upper())
print(a.split("@"))

b = "This    is a  test string       for testing   purposes."
data = b.split()
print(data)
new_b = " ".join(data)
print(new_b)

print(new_b.split("test"))

print(new_b.find("test", 15, 19))

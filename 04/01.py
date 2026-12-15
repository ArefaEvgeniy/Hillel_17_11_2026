a = []
b = [56,]
c = [1, 2, 3, 4, 5, "RT", False, [5, 0, -45.34], "TTT"]

print(c)
print(type(c))

my_str = "Hello, World!"

f = list(my_str)
print(f)
print(bool(b))
print(bool(a))

print(len(c))
print(len(my_str))

print(3 in c)
print(-45.34 in c)
print(-45.34 not in c)

print(c[0])
print(c[-1])
print(c[:6])
print(c[-2][-1])

print(id(c))

for item in c:
    print(item)

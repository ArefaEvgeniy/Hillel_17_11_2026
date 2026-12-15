c = [1, 3, 2, 3, [5, 3, 0, -45.34], 3, "TTT"]
a = [55, 77, 89]

print(id(c))
print(c.count(3))
print(c.count(33))
c.append(a)
c.extend(a)
print(id(c))
print(c)
c.reverse()
print(id(c))
print(c)
w = c.pop(-5)
print(c)
print(w)
c.insert(2, "Hello")
print(c)
c[3] = "World"
print(c)

new_list = ["Hello", "World", "1", "I", "am", "learning", "Python"]
new_list.sort()
print(new_list)

print(a * 3)
print(new_list)
new_list[1:4] = [1, 2, 3, 6, 7, 8, 9]
print(new_list)

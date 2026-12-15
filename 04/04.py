from copy import deepcopy


a = [5, 34, [1, 2, 3], 6]

b = deepcopy(a)


a[2].append("Hello")


print(a)
print(b)

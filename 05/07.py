my_set = {4, 10, 6, 9, 12}
new_set = frozenset(my_set)

print(new_set)
print(type(new_set))

set_2 = {1, 3, 4, 6, 7}
set_2.add(new_set)
print(set_2)

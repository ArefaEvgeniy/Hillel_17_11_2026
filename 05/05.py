import copy


input_list = [10, 1, 2, 3, 1, 4, 5, 6, 1, 7, 8, 9, 10, 12, 3, 1, 1, 4, 12, 4, 5, 6, 7, 8, 9, 10]
new_list = list(set(input_list))
print(new_list)

a_1 = ("dfger", "dfgfdg", "dfgfdg")
a_2 = copy.deepcopy(a_1)

print(a_1)
print(id(a_1))
print(a_2)
print(id(a_2))

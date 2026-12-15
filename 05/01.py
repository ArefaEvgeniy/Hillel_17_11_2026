my_list = [1, 2, -3, 4, 5, -56, 7, 8, -9, 10, 0]

new_list = []
for item in my_list:
    new_list.append(item**2)

print(new_list)

new_list_2 = [item**2 for item in my_list]
print(new_list_2)

new_list_3 = [item**2 for item in my_list if item > 0]
print(new_list_3)

new_list_4 = ["Hello" for item in my_list if item > 0]
print(new_list_4)

n = 5
new_list_5 = [None for _ in range(n)]
print(new_list_5)

for _ in range(n):
    print("Helllo")

numbers = {x: x * 2 for x in range(5)}
print(numbers)

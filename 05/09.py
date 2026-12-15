my_dict = {"1": "one", "2": "two", "3": "three", "4": "four", "5": "five"}

for item in my_dict:
    print(f"{item}: {my_dict[item]}")

print("--------------------")
for item in my_dict.items():
    print(f"{item[0]}: {item[1]}")

print("--------------------")
for key, value in my_dict.items():
    print(f"{key}: {value}")

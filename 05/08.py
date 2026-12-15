my_dict = {"key": "ключ", "mother": "мати", "father": "батько",
           "brother": "брат", "sister": "сестра", "father": "дідусь"}

print(len(my_dict))

print(my_dict["key"])
print(my_dict["father"])

person = {
    "name": "John",
    "age": 30,
    "city": "New York",
    "phones": ["123-456-7890", "987-654-3210"],
    "children":
        {
            "son": "Mike",
            "daughter":
                {
                    "name": "Anna",
                    "age": 5
                }
        }
}

print(person["city"])
print(person["children"]["daughter"]["age"])
if "phones" in person:
    print(person["phones"][0])
if "pets" in person:
    print(person["pets"])
print(person.get("name", "This is key does not exist in the dictionary"))
print(person.get("pets", "This is key does not exist in the dictionary"))
person.update({1: "one", True: "two", None: "none"})
print(person)
print("---------")
print(person.keys())
print(person.values())
print(person.items())

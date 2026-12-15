template_1 = "My name is {} and I am {} years old. {} is good name"
template_2 = "My name is {0} and I am {1} years old. {0} is good name"
template_3 = "My name is {name} and I am {age} years old. {name} is good name"


name = "Bob"
age = 25
print(template_1)
print(template_1.format(name, age, name))
print(template_1.format("Tom", 56, "Tom"))
print(template_2.format(name, age))
print(template_3.format(name=name, age=age))

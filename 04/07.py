template = "My name is %s and I am %d years old. %s is good name"


name = "Bob"
age = 25
print(template)
print(template % (name, age, name))
print(template % ("Tom", 56, "Tom"))

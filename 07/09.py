def func(a):
    res = a
    while True:
        res **= 2
        yield res


gen = func(2)
print(next(gen))
print(next(gen))
print(next(gen))

print("-------------------")
gen = func(2)
for item in gen:
    print(item)
    if item > 1000000000000000000000:
        break


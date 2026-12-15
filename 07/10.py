def func(a, stop):
    res = a
    while res**2 < stop:
        res **= 2
        yield res


gen = func(2, 10000000000000)
print(next(gen))
print(next(gen))
print(next(gen))

print("-------------------")
for item in gen:
    print(item)

print("Finished")

a = -100

if a > 0:
    res = 1
else:
    if a < 0:
        res = -1
    else:
        res = 0
print(res)


res = 1 if a > 0 else (-1 if a < 0 else 0)
print(res)

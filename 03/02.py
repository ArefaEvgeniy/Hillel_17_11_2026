a = 100

result = 0
n = 0
while n <= a:
    if n == 50:
        n += 1
        continue
    if n % 2 == 0:
        result += n  # result = result + n
        if result > 1000:
            break
    n += 1
    print(result)
else:
    print("Loop completed without break")

print("result =", result)

# 100 * 100 * 100 = 1000000

number = 1500


def factorial(n):
    if n <= 1:
        return 1
    else:
        return n * factorial(n - 1)


# print(factorial(number))

res = 1
while number > 1:
    res *= number
    number -= 1

print(res)

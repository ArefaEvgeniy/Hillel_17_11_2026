# Користувач вводить ціну товару і розмір знижки у %.
# Програма виводить кінцеву ціну.
# Приклад:
# Введіть ціну: 1000
# Введіть знижку (%): 15
# Ціна зі знижкою: 850.0


user_price = int(input("Enter price: "))
user_discount = int(input("Enter discount rate (%): "))
print("Price, including discount: ", round(user_price * (1 - user_discount / 100), 2))

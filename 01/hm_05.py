# Користувач вводить ціле число, програма виводить його останню цифру.
# Приклад:
# Введіть число: 347
# Остання цифра: 7


user_whole_number = int(input("Enter a whole number: "))
print("Last number: ", user_whole_number % 10)

# Користувач вводить кількість хвилин. Програма виводить, скільки це годин і хвилин.
# Приклад:
# Введіть кількість хвилин: 135
# 2 години 15 хвилин


minutes = int(input("Enter amount of minutes: "))
print(minutes, "minutes, it's:", (minutes // 60), "hours", (minutes % 60), "minutes")

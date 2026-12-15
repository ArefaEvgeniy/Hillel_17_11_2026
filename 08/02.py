sales = [2345.56, 1456.78, 567.89, 5678.90, 789.01, 3456.78, 1234.56, 789.01, 345.67, 4567.89]

# 1. Загальна сума продажів
total_sales = sum(sales)
# O(n) - обчислення суми елементів списку

# 2. Найбільша сума продажів
max_sale = max(sales)
# O(n) - пошук максимального значення в списку

# 3. Кількість продажів, що перевищують 1000
count = 0
for sale in sales:
    if sale > 1000:
        count += 1
# O(n) - перебір елементів списку та підрахунок кількості елементів, що задовольняють умові

# 4. Пошук повторів
duplicates = []

for i in range(len(sales)):
    for j in range(i + 1, len(sales)):
        if sales[i] == sales[j]:
            if sales[i] not in duplicates:
                duplicates.append(sales[i])
# O(n^3) - подвійний цикл для пошуку повторюваних елементів у списку

# O(n) + O(n) + O(n) + O(n^3) = O(n^3)

# 4. Пошук повторів можна оптимізувати до O(n) за допомогою використання множини (set):
duplicates_optimized = set()
for sale in sales:
    duplicates_optimized.add(sale)
# O(n) - перебір елементів списку та додавання їх до множини, що автоматично видаляє повтори

# O(n) + O(n) + O(n) + O(n) = O(n)

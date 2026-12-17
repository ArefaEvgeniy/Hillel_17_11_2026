# У вас є два списки з іменами користувачів, які відвідували сайт у перший та другий день
#
# day1_users = ["alice", "bob", "charlie", "david", "alice", "eva"]
# day2_users = ["bob", "frank", "eva", "george", "charlie", "charlie"]
# Завдання
#
# Створіть із цих списків дві множини set1 та set2.
# Виведіть список усіх унікальних користувачів за обидва дні (об'єднання).
# Знайдіть користувачів, які заходили і в перший, і в другий день (перетин).
# Знайдіть користувачів, які заходили тільки в перший день (різниця).

day1_users = ["alice", "bob", "charlie", "david", "alice", "eva"]
day2_users = ["bob", "frank", "eva", "george", "charlie", "charlie"]
set1 = set(day1_users)
set2 = set(day2_users)
all_users = set1 | set2
common_users = set1 & set2
only_day1 = set1 - set2
print("Усі унікальні користувачі:", sorted(all_users))
print("Заходили в обидва дні:", sorted(common_users))
print("Заходили тільки в перший день:", sorted(only_day1))

# Дано рядок з текстом:
#
# text = "python python java python c++ java python c++ javascript"
# Завдання:
#
# За допомогою Counter з модуля collections підрахуйте,
# скільки разів зустрічається кожна мова програмування.
# Виведіть топ-2 найпопулярніші мови програмування за допомогою
# відповідного методу.


from collections import Counter


text = "python python java python c++ java python c++ javascript"
words = text.split()
language_counts = Counter(words)
print("Кількість згадувань:", dict(language_counts))
print("Топ-2 мови:", language_counts.most_common(2))

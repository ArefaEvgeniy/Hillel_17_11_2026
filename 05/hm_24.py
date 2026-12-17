# Користувач вводить рядок. Ваше завдання - перевірити, чи може цей рядок бути ім'ям змінної.
#
# Змінна не може:
# - починатися з цифри
# - містити великі літери,
# - пробіл і знаки пунктуації (взяти можна тут string.punctuation),
#   окрім нижнього підкреслення "_".
# - бути жодним із зареєстрованих слів.
# - при цьому ім'я змінної може містити скільки завгодно символів "_",
#   але повне ім'я змінної не може складатись тільки з сімвола "_", якщо їх більше одного.
# Це означаю, що якщо ім'я змінної складається лише з символу _, то тоді він може бути лише 1,
# а от якщо є ще якісь символи крім ніжнього підкреслення, то тоді символів _ може бути скільки
# завгодно у назві змінної ;)
# Список зареєстрованих слів можна взяти із keyword.kwlist.
# У результаті перевірки на друк виводиться або True, якщо таке ім'я змінної допустимо, або False - якщо ні.
#
# Приклади імен змінних та результат перевірки (=> на друк виводити не потрібно :))
# _ => True
# __ => False
# ___ => False
# x => True
# get_value => True
# get value => False
# get!value => False
# some_super_puper_value => True
# Get_value => False
# get_Value => False
# get__value => True
# getValue => False
# 3m => False
# m3 => True
# assert => False
# assert_exception => True


import string
import keyword


result = True
name = input("Введіть рядок: ")
if len(name) > 1 and all(char == '_' for char in name):
    result = False
if name[0].isdigit():
    result = False
if any(char.isupper() or char in string.whitespace or
       char in string.punctuation.replace('_', '') for char in name):
    result = False
if name in keyword.kwlist:
    result = False

print(result)

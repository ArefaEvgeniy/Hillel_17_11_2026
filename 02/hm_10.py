# Створіть програму, яка перевіряє дані реєстрації.
# Користувач 4-ма окремими функціями input() вводить 4 значення:
# ім'я користувача, електронна адреса, вік та пароль.
#
# Наприклад:
# username = "student_01"
# email = "student@example.com"
# age = 20
# password = "Python123"
#
# При перевірці даних треба застосовувати наступні правила:
# ім'я користувача містить щонайменше 5 символів, не може починатись з числа і не має пробілів;
# електронна адреса обов'язково містить 1 символ @;
# вік може бути тільки з цифр і не менший за 16;
# пароль має щонайменше 8 символів, не може містити пробіли і не може складатись з одного й того ж символа;
# Програма повинна вивести загальний результат валідації (валідні данні чи ні) та окремо пояснити кожну
# невдалу перевірку (що саме не так саме у цьому значенні).


username = input("Enter your username: ")
email = input("Enter your email: ")
age = input("Enter your age: ")
password = input("Enter your password: ")

username_valid = len(username) >= 5 and " " not in username and not username[0].isdigit()
email_valid = email.count("@") == 1
age_valid = age.isdigit() and int(age) >= 16
password_valid = len(password) >= 8 and " " not in password and password != password[0]*len(password)

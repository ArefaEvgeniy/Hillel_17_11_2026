students = [
    {"name": "Олена", "grade": 95},
    {"name": "Андрій", "grade": 78},
    {"name": "Марія", "grade": 88}
]


def func(student):
    return student["grade"]


sorted_students = sorted(
    students,
    # key=func,
    key=lambda student: student["grade"],
    reverse=True
)

print(sorted_students)

class Teacher:
    def __init__(self, name, subject):
        self.name = name
        self.subject = subject

    def teach(self, student):
        print(f"{self.name} is teaching {student.name}.")


class Student:
    def __init__(self, name):
        self.name = name

    def learn(self, teacher):
        print(f"{self.name} is learning from {teacher.name}.")


teacher_1 = Teacher("Mr. Smith", "Mathematics")
student_1 = Student("Alice")

teacher_1.teach(student_1)

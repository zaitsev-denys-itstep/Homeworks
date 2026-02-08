

class StudentA:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        self.marks = {
            "math": [],
            "ukr": [],
            "english": []
        }

    def info(self):
        return f"{self.name}, {self.age} років, {self.marks}"


class Journal:
    def __init__(self):
        self.students = []

    def add_student(self, student):
        self.students.append(student)
        print("Студента додано.")

    def find_student(self, name):
        for s in self.students:
            if s.name == name:
                return s
        return None

    def set_mark(self, name, subject, mark):
        student = self.find_student(name)
        if student:
            student.marks[subject].append(mark)
            print("Оцінку поставлено.")
        else:
            print("Студента не знайдено.")

    def show_all(self):
        for s in self.students:
            print(s.info())


journal = Journal()
student1=StudentA(name="Іван", age=16)
journal.add_student(student1)
student2=StudentA(name="Максим", age=17)
journal.add_student(student2)
student3=StudentA(name="Даня", age=18)
journal.add_student(student3)



def menu():
    print("\n--- МЕНЮ ---")
    print("1 - Додати студента")
    print("2 - Поставити 2 бали")
    print("3 - Поставити 12 балів")
    print("4 - Показати всіх студентів")
    print("5 - Показати одного студента")
    print("6 - Видалити студента")
    print("0 - Вихід")
    user=int(input("Enter:"))
    if user == 1:
        pass







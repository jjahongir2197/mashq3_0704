class Student:
    def __init__(self, name, age, grade):
        self.name = name
        self.age = age
        self.grade = grade
        self.scores = []

    def add_score(self, score):
        self.scores.append(score)

    def average_score(self):
        if len(self.scores) == 0:
            return 0
        return sum(self.scores) / len(self.scores)

    def info(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Grade:", self.grade)
        print("Scores:", self.scores)
        print("Average:", self.average_score())


class StudentManager:
    def __init__(self):
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def find_student(self, name):
        for s in self.students:
            if s.name == name:
                return s
        return None

    def remove_student(self, name):
        student = self.find_student(name)
        if student:
            self.students.remove(student)

    def show_all_students(self):
        for s in self.students:
            s.info()
            print("----------------")

    def top_student(self):
        best = None
        best_avg = 0
        for s in self.students:
            avg = s.average_score()
            if avg > best_avg:
                best_avg = avg
                best = s
        return best


def create_students(manager):
    s1 = Student("Ali", 18, "A")
    s2 = Student("Vali", 17, "B")
    s3 = Student("Hasan", 19, "A")

    for i in range(5):
        s1.add_score(80 + i)

    for i in range(5):
        s2.add_score(70 + i)

    for i in range(5):
        s3.add_score(90 + i)

    manager.add_student(s1)
    manager.add_student(s2)
    manager.add_student(s3)


def run_student_system():
    manager = StudentManager()

    create_students(manager)

    manager.show_all_students()

    best = manager.top_student()
    if best:
        print("Top Student:")
        best.info()


run_student_system()

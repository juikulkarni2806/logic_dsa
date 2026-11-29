def get_grade(marks):
    if marks >= 90: return "A+"
    elif marks >= 80: return "A"
    elif marks >= 70: return "B"
    elif marks >= 60: return "C"
    elif marks >= 50: return "D"
    return "F"

class Student:
    def __init__(self, roll_no, name, marks):
        self.roll_no = roll_no
        self.name = name
        self.marks = marks

    def calculate_grade(self):
        return get_grade(self.marks)

class MeritStudent(Student):
    def calculate_grade(self):
        boosted = min(self.marks + 5, 100)
        return get_grade(boosted)

s = Student(101, "Asha", 88)
m = MeritStudent(102, "Ravi", 88)
print("Student grade:", s.calculate_grade())
print("Merit grade:", m.calculate_grade())
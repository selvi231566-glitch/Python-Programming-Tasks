class Student:
    def __init__(self, marks):
        self.marks = marks
    def grade(self):
        if self.marks >= 80:
            return "A"
        elif self.marks >= 60:
            return "B"
        elif self.marks >= 40:
            return "C"
        else:
            return "D"
s1 = Student(82)
print("Grade =", s1.grade())
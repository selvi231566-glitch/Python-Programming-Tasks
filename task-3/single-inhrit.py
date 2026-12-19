class person:
    def __init__(self,name):
        self.name = name
class Student(person):
    def __init__(self, name,roll):
        super().__init__(name)
        self.roll = roll
    def display(self):
        print("Name :",self.name)
        print("Roll :",self.roll)
s1 =Student("John",5)
s1.display()
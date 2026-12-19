class Parent:
    def show(self):
        print("This is my Parent Method")
class Child(Parent):
    def show(self):
        print("This is my overridden Method")
obj = Child()
obj.show()
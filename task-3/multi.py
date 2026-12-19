class Animal:
    def show1(self):
        print("Dog is an Animal")
class Mammal(Animal):
    pass
class Dog(Mammal):
    pass
d = Dog()
d.show1()
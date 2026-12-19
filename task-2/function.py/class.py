class Rectangle:
    def area(self,length,breadth):
        return length * breadth
    def perimeter(self,length,breadth):
        return 2 * (length + breadth)
r1 = Rectangle()
print("Area =",r1.area(4,6))
print("Perimeter =",r1.perimeter(4,6))
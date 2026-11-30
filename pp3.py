#Question: Create a Rectangle class with length and breadth. Add methods for area and perimeter, then print both for a rectangle of 5 by 3.
class Rectangle:
    def __init__(self,length,breadth):
        self.length=length
        self.breadth=breadth
    def Perimeter(self):
        return 2*(self.length+self.breadth)

    def Area(self):
        return (self.length*self.breadth)



r=Rectangle(5,3)
print("Perimeter:",r.Perimeter())
print("Area:",r.Area())
# Question: Create an abstract class Shape with an abstract method area(). Implement the method in Rectangle and Circle classes.
from abc import ABC, abstractmethod

class Shape(ABC):

    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def perimeter(self):
        pass

class Rectangle(Shape):
    def __init__(self,length,breadth):
        self.length=length
        self.breadth=breadth

    def area(self):
        return self.length*self.breadth

class Circle(Shape):
    def __init__(self,radius):
        self.radius=radius

    def area(self):
        return 3.14*self.radius**2

r=Rectangle(12,15)
c=Circle(14)

print("Area of Rectangle is : ",r.area())
print("Area of Circle is : ",c.area())
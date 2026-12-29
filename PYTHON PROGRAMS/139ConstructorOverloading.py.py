# Question: Create a Student class that accepts different numbers of arguments using default constructor parameters.
class Student:
    def __init__(self,name="Unknown",age=0,city=0):
        self.name=name
        self.age=age
        self.city=city

    def display(self):
        print(f"Name : {self.name}")
        print(f"Age : {self.age}")
        print(f"City : {self.city}")
        print()

s1=Student()
s2=Student("Shiva",)
s3=Student("Samarth",23)
s4=Student("Adarsh",25,"Jaipur")
s5=Student("",22,"")

s1.display()
s2.display()
s3.display()
s4.display()
s5.display()
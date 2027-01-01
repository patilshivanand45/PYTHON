# Question: Create a Person class with name and age. Create a Student class that inherits from Person and adds roll number and marks.
class Person:

    def __init__(self,name,age):
        self.name=name
        self.age=age

class Student(Person):

    def __init__(self,name,age,rollno,marks):
        super().__init__(name, age)
        self.rollno=rollno
        self.marks=marks

    def display(self):
        print(f"Name : {self.name}")
        print(f"Age : {self.age}")
        print(f"Roll No : {self.rollno}")
        print(f"Marks : {self.marks}")
        print()

s1=Student("Shiva",23,101,99)
s1.display()


# Question: Create a Vehicle class with a method start(). Create a Car class that inherits from Vehicle and adds a method drive().
class Vechile:

    def start(self):
        print("Start the Car...")

class Car(Vechile):

    def drive(self):
        print("Drive the Car..")

c1=Car()

c1.start()
c1.drive()


# Question: Create three classes: Grandfather, Father, and Son. Demonstrate multilevel inheritance.
class GrandFather:
    def show_grandfather(self):
        print("I am GrandFather class...")

class Father(GrandFather):
    def show_father(self):
        print("I am Father class...")

class Son(Father,GrandFather):
    def show_son(self):
        print("I am son class...")

s1=Son()

s1.show_grandfather()
s1.show_father()
s1.show_son()


# Question: Create two classes Father and Mother. Create a Child class that inherits from both classes.
class Father:
    def show_father(self):
        print("I am father class...")

class Mother:
    def show_mother(self):
        print("I am mother class...")

class Son(Father,Mother):
    def show_son(self):
        print("I am son class...")

s1=Son()

s1.show_father()
s1.show_mother()
s1.show_son()


# Question: Create a parent class Animal and two child classes Dog and Cat. Demonstrate hierarchical inheritance.
class Animal:
    def eat(self):
        print("Animals eat their food...")

class Dog(Animal):
    def bark(self):
        print("Dogs bark...")

class Cat(Animal):
    def meow(self):
        print("Cats meow...")

a1=Cat()
a2=Dog()

a1.meow()
a1.eat()
print()

a2.bark()
a2.eat()


# Question: Create a Person class with name and age. Create a Student class that inherits from Person and adds roll number and marks.
class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age


class Student(Person):
    def __init__(self, name, age,rollno,marks):
        super().__init__(name, age)
        self.rollno=rollno
        self.marks=marks

    def display(self):
        print(f"Name : {self.name}")
        print(f"Age : {self.age}")
        print(f"Roll no : {self.rollno}")
        print(f"Marks : {self.marks}")


s1=Student("Shiva",23,101,99)
s1.display()
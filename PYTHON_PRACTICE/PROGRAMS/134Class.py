# Question : Write a program to explain the concept of class and object in Python.

class Factory:
    a=12 #Attribute of class Factory

    def hello(self): # Method of class Factory
        print("Hello This is a function inside class")

    print("Hello this is print statement inside Factory class") # This will execute when the class is defined, not when an instance is created


print(Factory().a) # Accessing the attribute of the class
Factory().hello() # Calling the method of the class


# Question: Write a Python program to create a Student class with student name, age, and marks. Create an object and display its details.
class Student:

    def __init__(self,name,age,marks):
        self.name=name
        self.age=age
        self.marks=marks

    def display(self):
        print(f"Name : {self.name}")
        print(f"Age : {self.age}")
        print(f"Marks : {self.marks}")

s1=Student("Shiva",23,99)
s1.display()


# Question: Create an Employee class with employee ID, name, and salary. Create three objects and display their details.
class Employee:

    def __init__(self,id,name,salary):
        self.id=id
        self.name=name
        self.salary=salary

    def display(self):
        print(f"ID : {self.id}")
        print(f"Name : {self.name}")
        print(f"Salary : {self.salary}")
        print()

e1=Employee(101,"Shiva",99000)
e1.display()

e2=Employee(102,"Siddhant",98000)
e2.display()

e3=Employee(103,"Aishwarya",97000)
e3.display()


# Create a Calculator class with methods for addition, subtraction, multiplication, and division.
class Calculator:

    def add(self,a,b):
        print("Addition : ",a+b)

    def sub(self,a,b):
        print("Subtraction : ",a-b)

    def multiply(self,a,b):
        print("Multiplication : ",a*b)

    def divide(self,a,b):
        if b!=0:
            print("Division : ",a/b)
        else:
            print("Cannot Divide by Zero")

c1=Calculator()

c1.add(12,23)
c1.sub(12,23)
c1.multiply(12,23)
c1.divide(12,23)


# Question: Create a BankAccount class with account holder name and balance. Add methods to deposit money, withdraw money, and display the balance.
class BankAccount:

    def __init__(self,name,balance):
        self.name=name
        self.balance=balance

    def deposit(self,amount):
        self.balance+=amount
        print(f"Depositede Amount : {amount}")
        print(f"Available Balance : {self.balance}")
        print()

    def withdraw(self,amount):
        if self.balance>=amount:
            self.balance-=amount
            print(f"Withdrawed Amount : {amount}")
            print(f"Available Balance : {self.balance}")
            print()
        else:
            print("Insufficient Balance to withdraw..")
            print()

    def display(self):
        print(f"Account Holder name : {self.name}")
        print(f"Available Balance : {self.balance}")

account=BankAccount("Shiva",98000)

account.deposit(2000)
account.withdraw(50000)
account.withdraw(60000)
account.display()


# Question: Create a Student class with a class variable school and instance variables name and age. Display the details of multiple students.
class Student:

    school="TCS"

    def __init__(self,name,age):
        self.name=name
        self.age=age

    def display(self):
        print(f"Name : {self.name}")
        print(f"Age : {self.age}")
        print(f"School : {self.school}")
        print()

s1=Student("Shiva",24)
s2=Student("Avinash",22)
s3=Student("Ganesh",21)

s1.display()
s2.display()
s3.display()


# Create an Employee class demonstrating instance methods, class methods, and static methods.
class Employee:

    company="TCS"

    def __init__(self,name,salary):
        self.name=name
        self.salary=salary

    def display(self):
        print(f"Name : {self.name}")
        print(f"Salary : {self.salary}")
        print(f"Company : {self.company}")
        print()

    @classmethod
    def change_company(cls,name):
        cls.name=name

    @staticmethod
    def message():
        print("Welcome to the Employee Management System...")

e1=Employee("Shiva",98000)

e1.display()

e1.change_company("Infosys")
print("Company : ",Employee.company)

e1.message()
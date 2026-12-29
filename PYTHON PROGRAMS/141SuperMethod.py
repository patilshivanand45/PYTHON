# Question: Create a parent class Employee and a child class Manager. Use super() to access the parent constructor and method.
class Employee:
    def __init__(self,name,team):
        self.name=name
        self.team=team

    def display(self):
        print(f"Name : {self.name}")
        print(f"Team : {self.team}")

class Manager(Employee):
    def __init__(self,name,team,salary):
        super().__init__(name,team)
        self.salary=salary

    def display(self):
        super().display()
        print(f"Salary : {self.salary}")

m=Manager("Sahil","Monitoring",45000)
m.display()
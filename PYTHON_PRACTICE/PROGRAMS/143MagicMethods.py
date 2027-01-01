# # Question: Create a Student class and use the __str__() method to display student details directly using the print() function.
class Student:
    def __init__(self,name,age,marks):
        self.name=name
        self.age=age
        self.marks=marks

    def __str__(self):
        return f"Name : {self.name} \nAge : {self.age} \nMarks : {self.marks}"

s1=Student("Shiva",23,99)
print(s1)


# Question: Create a Team class containing a list of team members. Use __len__() to return the number of members.
class Team:
    def __init__(self,members):
        self.members=members

    def __len__(self):
        return len(self.members)

t1=Team(["Rohit","Shubhman","Virat","Shreyas","Ishan","Rahul"])
print("Total members are : ",len(t1))
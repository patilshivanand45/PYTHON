# Question: Write a program to print Name and tell if you can vote.

name=input("Enter your namwe :- ")
age=int(input("Enter your age :-"))

if age>=18:
    print(f"{name} you are a valid voter.")
else:
    print(f"{name} you are not a valid voter, you can vote after {18-age} years.")
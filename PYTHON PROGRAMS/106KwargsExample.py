# Question: Write a function to display employee details using **kwargs.

def employee(**kwargs):
    for key,value in kwargs.items():
        print(f"{key} : {value}")

employee(Name="Shiva",age=24,City="Nanded")
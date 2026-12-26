# Question: Write a function to display student details using keyword arguments.

def student(name,age,city="Pune"):
    print("Name : ",name)
    print("Age : ",age)
    print("City : ",city)

student("Shiva",24)
student(age=23,name="Vaishnavi")
student(city="Shirdi",age=24,name="Tanmay")
student("Shraddha",26,"Sangli")
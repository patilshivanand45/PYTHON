# Question: Write a Python program to calculate a student’s result and display the grade or distinction based on marks.
marks=float(input("Enter your Marks : "))

if marks<=100 and marks>=80:
    print("Congratulations!! Passed with Distinction")
elif marks<80 and marks>=65:
    print("Congratulations!! You are Passed")
elif marks>=35 and marks<65:
    print("Congratulations!! You are passed but needed improvement")
elif marks<35 and marks>=0:
    print("Sorry!! you had failed the Exam")
else:
    print("Please!! Enter valid marks..")
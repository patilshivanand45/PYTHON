# Question: Write a Python program to store student records in a CSV file and view it.
import csv

students=[["ID","Name","Age"],
          [101,"Shiva",24],
          [102,"Shyam",23],
          [103,"Anand",25]]

with open("students.csv","w",newline="")as file:
    writer=csv.writer(file)
    writer.writerows(students)

print("CSV file created successfully")

with open("students.csv","r")as file:
    result=file.read()
print(result)


# Question: Write a Python program to read student records from a CSV file.
import csv

with open("students.csv","r")as file:
    result=file.read()

print(result)


# Question: Read and display all CSV records.
import csv

with open("students.csv","r")as file:
    reader=csv.DictReader(file)

    for row in reader:
        print(row)


# Question: Search for a student by ID in a CSV file.
import csv

id=input("Enter Id : ")

with open("students.csv","r")as file:
    reader=csv.DictReader(file)

    for row in reader:
        if row["ID"]==id:
            print("Student found : ",row)
            break
    else:
        print("No record found..")


# Question: Add a new student record to a CSV file.
import csv

student=[input("Enter ID : "),
         input("Enter Name : "),
         input("Enter Age : "),
         input("Enter Course : "),
         input("Enter Marks : "),
         input("Enter City : ")]

with open("students.csv","a",newline="")as file:
    file.write("\n")
    writer=csv.writer(file)
    writer.writerow(student)

print("Student added Successfully...")


# Question: Append multiple student records to a CSV file.
import csv

n=int(input("How many records you want to add : "))

with open("students.csv","a",newline="")as file:
    writer = csv.writer(file)

    for i in range(n):
        student=[input("Enter ID : "),
         input("Enter Name : "),
         input("Enter Age : "),
         input("Enter Course : "),
         input("Enter Marks : "),
         input("Enter City : ")]

    file.write("\n") if i == 0 else None
    writer.writerow(student)

print("Student added Successfully...")


# Question: Delete a student record from a CSV file.
import csv

print("---To delete record---")
del_id=input("Input ID : ")
stud=[]

with open("students.csv","r")as file:
    reader = csv.DictReader(file)

    for row in reader:
        if row["ID"]!=del_id:
            stud.append(row)

with open('students.csv','w',newline="")as file:
        writer=csv.DictWriter(file,fieldnames=["ID","Name","Age","Course","Marks","City"])
        writer.writeheader()
        writer.writerows(stud)
    
print("Record Deleted Successfully...")


# Question: Calculate the average age of students from a CSV file.
import csv

print("---Average Age---")
count=0
sum=0

with open("students.csv","r")as file:
    reader = csv.DictReader(file)

    for row in reader:
        sum+=int(row["Age"])
        count+=1

avg=sum/count

if count>0:
    print(f"Average age of {count} is :{avg}")
else:
    print("No Records Found")


# Question: Filter students based on age from a CSV file.
import csv

age=input("Enter age to view records : ")
stud=[]

with open("students.csv","r")as file:
    reader=csv.DictReader(file)

    for row in reader:
        if row["Age"]==age:
            print(row)
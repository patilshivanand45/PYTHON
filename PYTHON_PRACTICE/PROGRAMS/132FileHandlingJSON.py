# Question: Read and display all JSON student records.
import json

with open("students.json","r")as file:
    reader=json.load(file)

for i in reader["students"]:
    print(i)


# Question: Add a new student record to JSON data.
import json

with open("students.json","r")as file:
    reader=json.load(file)

new_stud={"id": 11,
          "name": "Rohit",
          "age": 24,
          "course": "Python",
          "marks": 55,
          "city": "Mumbai"}

reader["students"].append(new_stud)

with open("students.json","w")as file:
    json.dump(reader, file, indent=4)

print("Student added successfully")


# Question: Write a Python program to store and read data using a JSON file.
import json

with open("students.json","r")as file:
    reader=json.load(file)

new_student={"id": 12,
            "name": "Virat",
            "age": 29,
            "course": "SQL",
            "marks": 79,
            "city": "Delhi"}

reader["students"].append(new_student)

with open("students.json","w")as file:
    json.dump(reader,file,indent=4)

print(reader)


# Question: Search for a student by ID in JSON data.
import json

search_id=int(input("Enter ID to search student : "))
with open("students.json","r")as file:
    reader=json.load(file)

for stud in reader["students"]:
    if stud["id"]==search_id:
        print(stud)
        break
else: 
    print("Student not found, Enter correct id!!")


# Question: Update student details in a JSON file.
import json

search_id=int(input("Enter ID to update student details : "))
with open("students.json","r")as file:
    reader=json.load(file)

for stud in reader["students"]:
    if stud["id"]==search_id:
        stud["name"]= input("Enter name : ")
        stud["age"]= int(input("Enter age : "))
        stud["course"]= input("Enter course : ")
        stud["marks"]= int(input("Enter marks : "))
        stud["city"]= input("Enter city : ")
        print("Student data updated succcessfully....")
        break
else:
    print("Student not found.. Enter correct ID...")

with open("students.json","w")as file:
    json.dump(reader,file,indent=4)


# Question: Delete a student record from JSON data.
import json

del_id=int(input("Enter ID to delete student details : "))
with open("students.json","r")as file:
    reader=json.load(file)

reader["students"]=[stud for stud in reader["students"] 
      if stud["id"]!=del_id]
        
with open("students.json","w")as file:
    json.dump(reader,file,indent=4)

print("Student Deleted successfully...")


# Question: Write a Python program to access nested JSON data.
import json

data = {
    "student": {
            "id": 11,
            "name": "Rohit",
            "age": 24,
            "course": "Python",
            "marks": 55,
            "city": "Mumbai"
    }
}

print("Name:", data["student"]["name"])
print("City:", data["student"]["city"])
print("Course:", data["student"]["course"])


# Question: Convert a Python dictionary into a JSON string and display it.
import json

student={"id": 11,
            "name": "Rohit",
            "age": 24,
            "course": "Python",
            "marks": 55,
            "city": "Mumbai"
    }

json_format=json.dumps(student,indent=4)

print("Type : ",type(json_format))
print(json_format)
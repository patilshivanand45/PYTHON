# Question: Write a Python program to create and print a dictionary, also using its key and with get()..
student = {
    "name": "Rahul",
    "age": 21,
    "city": "Pune"
}

print(student)
print(student["name"])
print(student["age"])
print(student.get("name"))


# Question: Write a Python program to demonstrate different dictionary methods such as
# keys(), values(), items(), get(), update(), pop(), popitem(), setdefault(), copy(), and clear().
d1 = {
    "name": "Rahul",
    "age": 21,
    "city": "Pune",
    "course": "Python"
}

print("Original Dictionary:", d1)

print("Dictionary Keys:", d1.keys())

print("Dictionary Values:", d1.values())

print("Dictionary Items:", d1.items())

print("Accessing Value using get():", d1.get("name"))

d1.update({"age": 22, "salary": 25000})
print("After update():", d1)

d1.setdefault("gender", "Male")
print("After setdefault():", d1)

d2 = d1.copy()
print("Copied Dictionary:", d2)

d1.pop("city")
print("After pop():", d1)

d1.popitem()
print("After popitem():", d1)

d1.clear()
print("After clear():", d1)
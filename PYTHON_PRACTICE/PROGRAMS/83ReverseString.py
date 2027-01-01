# Question: Write a Python program to reverse a string without using built-in reverse functions.

str=input("Enter a String :")
rev=""

for i in str:
    rev=i+rev

print(rev)
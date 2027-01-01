# Question: Write a Python program to check whether a string is a palindrome.

str=input("Enter a string : ")
rev=""

for i in str:
    rev=i+rev

print(rev)

if str==rev:
    print("String is Palindrome")
else:
    print("String is not Palindrome")
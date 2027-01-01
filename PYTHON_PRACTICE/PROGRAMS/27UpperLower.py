# Question: Write a Python program to check whether a string contains uppercase or lowercase characters.
str=input("Enter a string : ")

if str.isupper():
    print("Uppercase")
elif str.islower():
    print("Lower")
else:
    print("Not a Uppercase nor Lower")
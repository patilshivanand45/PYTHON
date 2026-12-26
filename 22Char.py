# Question: Write a Python program to check whether an entered character is an alphabet, numeric value, decimal value, or special character.
ch=input("Enter a character : ")

if ch.isalpha():
    print("It is a Alphabet")
elif ch.isnumeric():
    print("It is a numeric value")
elif ch.isdecimal():
    print("It is a decimal value")
else:
    print("Special Character")
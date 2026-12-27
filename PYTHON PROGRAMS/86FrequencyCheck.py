# Question: Write a Python program to find the frequency of each digit in a number.

num=input("Enter a number :")

for digit in "0123456789":
    count = 0

    for i in num:
        if i == digit:
            count += 1

    if count > 0:
        print(digit, "=", count)
# Question: Write a Python program to stop accepting numbers when the user enters a negative number.

while True:
    num=int(input("Enter a number: "))

    if num<0:
        print("Negative number entered")
        break

    print("Number =", num)
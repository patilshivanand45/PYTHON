# Question: Write a function to find the factorial of a number.

def fact():
    num=int(input("Enter a number : "))
    factorial=1

    for i in range(1,num+1):
        factorial=factorial*i

    print(f"Factorial of {num} are : {factorial}")

fact()
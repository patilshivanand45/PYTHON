# Question: Write a function to print numbers from 1 to N.

def series():
    n=int(input("Enter a number : "))

    for i in range(1,n+1):
        print(i,end=" ")

series()
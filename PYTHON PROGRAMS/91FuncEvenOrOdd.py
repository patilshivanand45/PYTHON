# Question: Write a function to check whether an entered positive number is even or odd.
def evenOdd():
    num=int(input("Enter a number : "))
    if num>0:
        if num%2==0:
            print(f"{num} is an Even number")
        else:
            print(f"{num} is Odd number")
    else:
        print("Please!! Enter number Greater than 0")

evenOdd()
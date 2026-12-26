# Question: Write a function to check even or odd using a parameter.

def evenOdd(num):
    if num>0:
        if num%2!=0:
            print(f"{num} is an Odd number")
        else:
            print(f"{num} is an Even number")
    else:
        print("Enter number greater than 0")

evenOdd(12)
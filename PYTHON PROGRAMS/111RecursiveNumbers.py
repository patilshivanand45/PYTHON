# Question: Write a recursive function to print numbers from 1 to 10.

def numbers(num):
    if num>10:
        return

    print(num)
    numbers(num+1)

numbers(1)
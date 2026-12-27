# Question: Write a recursive function to print numbers from 10 to 1.

def numbers(num):
    if num<1:
        return

    print(num)
    numbers(num-1)

numbers(10)
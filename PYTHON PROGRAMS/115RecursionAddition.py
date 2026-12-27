# Question: Find the sum of digits of a number using recursion.

def digits(num):
    if num==0:
        return 0

    return num%10 + digits(num//10)

num=1233445
print("Sum is : ",digits(num))
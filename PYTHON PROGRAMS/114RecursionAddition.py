# Question: Find the sum of numbers from 1 to N using recursion.

def add(num):
    if num==0:
        return 0

    return num+add(num-1)

n=5
print("Sum is : ",add(n)) 

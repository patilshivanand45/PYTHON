# Question: Write a Python program to count even and odd numbers from 1 to N.

n=int(input("Enter a number :"))
even=0
odd=0

for i in range(1,n+1):
    if i%2==0:
        even+=1
    else:
        odd+=1

print("Even's are : ",even)
print("Odd's are : ",odd)
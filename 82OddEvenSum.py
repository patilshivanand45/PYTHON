# Question: Write a Python program to calculate the sum of even and odd numbers separately from 1 to N.
n=int(input("Enter a number : "))

even=0
odd=0

for i in range(1,n+1):
    if i%2==0:
        even+=i
    else:
        odd+=i

print("Even sum is :",even)
print("Odd sum is :",odd)
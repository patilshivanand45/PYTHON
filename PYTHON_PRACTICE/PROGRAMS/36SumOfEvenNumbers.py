# Question: Write a Python program to calculate the sum of even numbers from 1 to N.
num=int(input("Enter a number : "))
sum=0

for i in range(2,num+1,2):
    sum+=i
print("Sum=",sum)
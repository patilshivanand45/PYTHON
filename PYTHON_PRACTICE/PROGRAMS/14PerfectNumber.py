# Question: Write a program to chehck if number is a perfect number or not.

num=int(input("Enter a number :"))
sum=0
for i in range(1,num):
    if num%i==0:
        sum+=i
if sum==num:
    print(num," is a Perfect number")
else:
    print(num," is not a perfect number")
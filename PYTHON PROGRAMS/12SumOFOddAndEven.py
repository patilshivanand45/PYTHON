# Question: Write a program to print sum of even and odd numbers.

num=int(input("Enter a number : "))
sum1=0
sum2=0
for i in range(1,num+1):
    if i%2==0:
        sum1+=i
    else:
        sum2+=i

print("Sum of Even numbers is : ",sum1)
print("Sum of Odd numbers is : ",sum2)
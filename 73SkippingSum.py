# Question: Write a Python program to calculate the sum of numbers from 1 to 20 while skipping multiples of 3.

sum=0

for i in range(1,21):
    if i%3==0:
        continue

    sum+=i

print("total=",sum)
# Question: Write a Python program to create a tuple and print all its elements.
t1=(1,2,3,'Shiva',"Patil",4.5)
print("Tuple : ",t1)


# Question: Write a Python program to access the first and last elements of a tuple.
t1=(10,20,30,40,50,60,70,80,90,90,20,50)
print("First Element : ",t1[0])
print("Last Element : ",t1[-1])


# Question: Write a Python program to find the length of a tuple without using the len() function.
t1=(10,20,30,40,50,60,70,80,90,90,20,50)
print("Length of tuple is : ",len(t1))


# Question: Write a Python program to find the sum of all elements in a tuple without using the sum() function.
t1=(10,20,30,40,50,60,70,80,90,90,20,50)
sum=0

for i in t1:
    sum+=i

print("Total is : ",sum)


# Question: Write a Python program to find the maximum element in a tuple without using the max() function.
t1=(10,20,30,40,50,60,70,80,90,90,20,50)
max=float('-inf')

for i in t1:
    if i>max:
        max=i

print("Maximum : ",max)


# Question: Write a Python program to find the minimum element in a tuple without using the min() function.
t1=(10,20,30,40,50,60,70,80,90,90,20,50)
min=float('inf')

for i in t1:
    if i<min:
        min=i

print("Minimum : ",min)


# Question: Write a Python program to count how many times a given element occurs in a tuple without using the count() method.
num=90
t1=(10,20,30,40,50,60,70,80,90,90,20,50)
count=0

for i in t1:
    if i==num:
        count+=1

print("Count is : ",count)
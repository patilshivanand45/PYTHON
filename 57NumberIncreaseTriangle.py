# Question: Write a Python program to print a triangle pattern of continuously increasing numbers.
n=1

for i in range(1,6):
    for j in range(1,i+1):
        print(n,end=" ")
        n+=1
    print()
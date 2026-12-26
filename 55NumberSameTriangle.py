# Question: Write a Python program to print a number triangle in which each row contains the same number.
for i in range(1,6):
    for j in range(1,i+1):
        print(i,end=" ")
    print()
# Question: Write a Python program to print a reverse number sequence in each row of a triangle.
for i in range(1,6):
    for j in range(i,0,-1):
        print(j,end=" ")
    print()
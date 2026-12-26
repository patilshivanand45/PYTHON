# Question: Write a Python program to print an inverted number triangle pattern.
for i in range(5,0,-1):
    for j in range(1,i+1):
        print(j,end=" ")
    print()
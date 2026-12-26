# Question: Write a Python program to print an inverted right-angled triangle star pattern.
for i in range(6,0,-1):
    for j in range(i):
        print(" * ",end=" ")
    print()
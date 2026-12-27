# Question: Write a Python program to print a multiplication grid from 1 to 5.

for i in range(1,6):
    for j in range(1,6):
        print(i*j,end="\t")

    print()
# Question: Write a Python program to print multiplication tables from 1 to 5 using nested loops.

for i in range(1,6):
    print("Table of ",i)

    for j in range(1,11):
        print(i," X ",j," = ",i*j)

    print()

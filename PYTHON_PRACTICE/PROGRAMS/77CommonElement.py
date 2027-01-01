# Question: Write a Python program to find common elements between two lists using nested loops.

list1=[1,2,3,4,5]
list2=[4,5,6,7,8,9]

for i in list1:
    for j in list2:
        if i==j:
            print(i)
# Question: Write a program to create a nested list and print all elements.
list1=[[10,20,30],
       [40,50,60],
       [70,80,90]]

for i in list1:
    for j in i:
        print(j,end=" ")
    print()


# Question: Write a program to access elements from a nested list using indexing.
list1=[[10,20,30],
       [40,50,60],
       [70,80,90]]

print(list1[0][0])
print(list1[1][1])
print(list1[2][2])


# Question: Write a program to find the sum of all elements in a nested list.
list1=[[10,20,30],
       [40,50,60],
       [70,80,90]]
sum=0

for i in list1:
    for j in i:
        sum+=j

print("Sum : ",sum)


# Question: Write a program to find the largest element in a nested list.
list1=[[10,20,30],
       [40,50,60],
       [70,80,90]]
largest=float('-inf')

for i in list1:
    for j in i:
        if j>largest:
            largest=j

print("Largest number is : ",largest)


# Question: Write a program to find the sum of each row in a nested list.
list1=[[10,20,30],
       [40,50,60],
       [70,80,90]]
sum=0

for i in list1:
    for j in i:
        sum+=j

    print("Sum is : ",sum)


# Question: Write a program to find the sum of each column in a nested list.
list1=[[10,20,30],
       [40,50,60],
       [70,80,90]]

for i in range(len(list1[0])):
    sum=0

    for j in range(len(list1)):
        sum+=list1[j][i]

    print("Sum is : ",sum)


# Question: Write a program to print the diagonal elements of a matrix.
list1=[[10,20,30],
       [40,50,60],
       [70,80,90]]

for i in range(len(list1)):
    print(list1[i][i])


# Question: Write a program to find the sum of diagonal elements of a matrix.
list1=[[10,20,30],
       [40,50,60],
       [70,80,90]]
sum=0

for i in range(len(list1)):
    sum+=list1[i][i]

print("Sum is : ",sum)


# Question: Write a program to transpose a matrix.
list1=[[1, 2, 3],
       [4, 5, 6],
       [7, 8, 9]]

result = []

for i in range(len(list1[0])):
    row = []

    for j in range(len(list1)):
        row.append(list1[j][i])

    result.append(row)

for i in result:
    print(i)
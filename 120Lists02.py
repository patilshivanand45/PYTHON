# Question: Write a program to print the first three elements of a list using slicing.
list1=[12,0,-34,56,78,-90,89,76,-42,12,34,56,-98,-76,54,4,-32,45,67,-78]
print("First 3 elements are : ",list1[:3])


# Question: Write a program to print the last three elements of a list using slicing.
list1=[12,0,-34,56,78,-90,89,76,-42,12,34,56,-98,-76,54,4,-32,45,67,-78]
print("Last 3 elements are : ",list1[-3:])


# Question: Write a program to print elements from index 2 to index 5.
list1=[12,0,-34,56,78,-90,89,76,-42,12,34,56,-98,-76,54,4,-32,45,67,-78]
print("Elements from index 2-5 are : ",list1[2:6])


# Question: Write a program to reverse a list using slicing.
list1=[12,0,-34,56,78,-90,89,76,-42,12,34,56,-98,-76,54,4,-32,45,67,-78]
print("Reverse list is :",list1[::-1])


# Question: Write a program to print alternate elements of a list.
list1=[12,0,-34,56,78,-90,89,76,-42,12,34,56,-98,-76,54,4,-32,45,67,-78]
print("Alternate elements list is : ",list1[::2])


# Question: Write a program to print alternate elements starting from the second element.
list1=[12,0,-34,56,78,-90,89,76,-42,12,34,56,-98,-76,54,4,-32,45,67,-78]
print("Alternate Elements from 2 : ",list1[1::2])


# Question: Write a program to copy one list into another list.
list1=[12,0,-34,56,78,-90,89,76,-42,12,34,56,-98,-76,54,4,-32,45,67,-78]
print("Original list: ",list1)
print("Copied list : ",list1.copy())


# Question: Write a program to perform different operaations on a list.
list1=[12,0,-34,56,78,-90,89,76,-42,12,34,56,-98,-76,54,4,-32,45,67,-78]
print(list1.insert(2,999))
print(list1.remove(999))
print(list1.pop(5))
print(list1.pop())
print(list1.clear())


# Question: Write a program to find the total and average of list elements.
list1=[12,0,-34,56,78,-90,89,76,-42,12,34,56,-98,-76,54,4,-32,45,67,-78]
total=0
count=0

for i in list1:
    total+=i
    count+=1

print("Total is : ",total)
print("Average is : ",total/count)


# Question: Write a program to find the sum of positive and negative numbers separately.
list1=[12,0,-34,56,78,-90,89,76,-42,12,34,56,-98,-76,54,4,-32,45,67,-78]
positive=0
negative=0

for i in list1:
    if i>0:
        positive+=i
    else:
        negative+=i

print("Sum of positive elements : ",positive)
print("Sum of negative elements : ",negative)


# Question: Write a program to move all zeros to the end of a list.
list1=[12,0,-34,56,78,-90,89,76,-42,12,34,56,-98,-76,54,4,-32,45,67,-78]
new_list=[]

for i in list1:
    if i!=0:
        new_list.append(i)

for i in list1:
    if i==0:
        new_list.append(i)

print("New list is : ",new_list)


# Question: Write a program to find the maximum difference between two elements in a list.
list1=[12,0,-34,56,78,-90,89,76,-42,12,34,56,-98,-76,54,4,-32,45,67,-78]
largest=float('-inf')
smallest=float('inf')

for i in list1:
    if i>largest:
        largest=i

for i in list1:
    if i<smallest:
        smallest=i

difference=largest-smallest
print("Difference is : ",difference)


# Question: Write a program to check whether a list is sorted in ascending order.
list1=[12,0,-34,56,78,-90,89,76,-42,12,34,56,-98,-76,54,4,-32,45,67,-78]
flag=True

for i in range(len(list1)-1):
    if list1[i]>list1[i+1]:
        flag=False
        break

if flag:
    print("List is sorted")
else:
    print("List is not sorted")


# Question: Write a program to rotate a list one position to the left.
list1=[1,2,3,4,5,6,7,8,9]
new_list=[]
first=list1[0]

for i in range(1,len(list1)):
    new_list.append(list1[i])

new_list.append(first)
print(new_list)


# Question: Write a program to rotate a list one position to the right.
list1=[1,2,3,4,5,6,7,8,9]
new_list=[]
first=list1[-1]

new_list.append(first)
for i in range(len(list1)-1):
    new_list.append(list1[i])

print(new_list)


# Question: Write a program to find the intersection of two lists without using set().
list1=[10,20,30,40,50]
list2=[30,40,50,60,70,50]
result=[]

for i in list1:
    if i in list2 and i not in result:
        result+=[i]

print(result)


# Question: Write a program to find the union of two lists without using set().
list1=[10,20,30,40,50]
list2=[30,40,50,60,70]
result=[]

for i in list1:
    if i not in result:
        result+=[i]

for i in list2:
    if i not in result:
        result+=[i]

print(result)


# Question: Write a program to find the difference between two lists.
list1=[10,20,30,40,50]
list2=[30,40,50,60,70]
result=[]

for i in list1:
    if i not in list2:
        result+=[i]

for i in list2:
    if i not in list1:
        result+=[i]

print(result)


# Question: Write a program to find all pairs in a list whose sum is equal to a given target.
list1=[10,20,30,40,50]

for i in range(len(list1)):
    for j in range(i+1,len(list1)):
        if list1[i]+list1[j]==90:
            print(list1[i],list1[j])


# Question: Write a program to find the missing numbers from a list containing numbers from 1 to n.
list1=[10,20,30,40,50]
n=20
result=[]

for i in range(1,n+1):
   # for j in list1:
    if i not in list1:
        result.append(i)

print(result)


# Question: Write a program to find the product of all elements in a list.
list1=[1,2,3,4,5]
result=1
for i in list1:
    result*=i

print(result)
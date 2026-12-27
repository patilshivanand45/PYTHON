# Question: Write a program to create a list and print its elements.
list1=[1,2,-34,45.89,45,45,"Shiva",'Patil']
print(list1)


# Question: Write a program to access elements from a list using indexing.
list1=[1,2,-34,45.89,45,45,"Shiva",'Patil']
print(list1[2])


# Question: Write a program to access list elements using negative indexing.
list1=[1,2,-34,45.89,45,45,"Shiva",'Patil']
print(list1[-2])


# Question: Write a program to find the length of a list without using the len() function.
list1=[1,2,-34,45.89,45,45,"Shiva",'Patil']
count=0

for i in list1:
    count+=1

print("Count is : ",count)



# Question: Write a program to find the sum of all elements in a list without using the sum() function.
list2=[1,2,3,4,5,6,7,8,9,0]
sum=0

for i in list2:
    sum+=i

print("Total is : ",sum)



# Question: Write a program to find the largest element in a list without using max().
list2=[1,2,3,4,5,6,7,8,9,0]
largest=list2[0]

for i in list2:
    if i>largest:
        largest=i

print("Largest number is : ",largest)



# Question: Write a program to find the smallest element in a list without using min().
list2=[1,2,3,4,5,6,7,8,9,0]
smallest=list2[0]

for i in list2:
    if i<smallest:
        smallest=i

print("Smallest number is : ",smallest)



# Question: Write a program to count even and odd numbers in a list.
list2=[1,2,3,4,5,6,7,8,9,0]
even=0
odd=0

for i in list2:
    if i%2==0:
        even+=1
    else:
        odd+=1

print("Even are : ",even)
print("Odd are : ",odd)


# Question: Write a program to separate even and odd numbers into two different lists.
list2=[1,2,3,4,5,6,7,8,9,0]
even=[]
odd=[]

for i in list2:
    if i%2==0:
        even+=[i]
    else:
        odd+=[i]
print("Even are : ",even)
print("Odd are : ",odd)



# Question: Write a program to reverse a list without using reverse() or slicing.
list2=[1,2,3,4,5,6,7,8,9,0]
rev=[]

for i in range(len(list2)):
   # rev=rev+[(list2[-i-1])]
    rev.append(list2[-i-1])

print("Reverse list is : ",rev)



# Question: Write a program to find the second-largest element in a list without using sort().
list3=[111,22,53,74,95,69,7,85,9,10,0,94]
largest=float('-inf')
sec_largest=float('-inf')

for i in list3:
    if i>largest:
        sec_largest=largest
        largest=i
    elif i>sec_largest and i!=largest:
        sec_largest=i

print(f"Second Largest number is : {sec_largest}")



# Question: Write a program to find the second-smallest element in a list without using sort().
list3=[1,22,53,74,95,69,7,85,9,10,0,94,-9]
smallest=float('inf')
sec_smallest=float('inf')

for i in list3:
    if i<smallest:
        sec_smallest=smallest
        smallest=i
    elif i>smallest and i<sec_smallest:
        sec_smallest=i

print("Second smallest is : ",sec_smallest)



# Question: Write a program to remove duplicate elements from a list without using set().
list3=[1,22,53,74,95,69,7,85,9,10,0,94,-9,22,95,9,7]
result=[]

for i in list3:
    if i not in result:
        result+=[i]

print("Result : ",result)



# Question: Write a program to find duplicate elements in a list without any functions.
list3=[1,22,53,74,95,69,7,85,9,10,0,94,-9,22,95,9,7]
result=[]
result1=[]

for i in list3:
    if i in result:
        result1+=[i]
        continue
    else:
        result+=[i]

# Question: print("Result : ",result)
print("Duplicate Elements are : ",result1)



# Question: Write a program to find duplicate elements in a list.
list3=[1,22,53,74,95,69,7,85,9,10,0,94,-9,22,95,9,7]
duplicate = []

for i in list3:
    if list3.count(i) > 1 and i not in duplicate:
        duplicate.append(i)

print("Duplicates:", duplicate)



# Question: Write a program to count the frequency of each element in a list.
list3=[1,22,53,74,95,69,7,85,9,10,0,94,-9,22,95,9,7]
checked=[]

for i in list3:
    if i not in checked:
        print(i," : ",list3.count(i))
        checked.append(i)



# Question: Write a program to find the index position of an element without using index().
list3=[1,22,53,74,95,69,7,85,9,10,0,94,-9,22,95,9,7]
element=int(input("Enter a number to find it's index : "))
found=False

for i in range(len(list3)):
    if element==list3[i]:
        print("Index of ",element," is : ",i)
        found=True

if found==False:
    print("Not Found")



# Question: Write a program to merge two lists into one list without using extend().
list2=[1,2,3,4,5,6,7,8,9,0]
list3=[1,22,53,74,95,69,7,85,9,10,0,94,-9,22,95,9,7]
merged=[]

for i in list2:
    merged+=[i]

for i in list3:
    merged+=[i]

print("Merged list : ",merged)



# Question: Write a program to find common elements between two lists.
list2=[1,2,3,4,5,6,7,8,9,0]
list3=[1,22,53,74,95,69,7,85,9,10,0,94,-9,22,95,9,7]
common=[]

for i in list2:
    for j in list3:
        if i==j and i not in common:
            common+=[i]

print("Common elements are : ",common)


# Question: Write a program to find elements that are present in the first list but not in the second list.
list2=[1,2,3,4,5,6,7,8,9,0]
list3=[1,22,53,74,95,69,7,85,9,10,0,94,-9,22,95,9,7]
output=[]

for i in list2:
    if i not in list3:
        output+=[i]

print("Elements are : ",output)



# Question: Write a program to sort a list in ascending order without using sort().
list3=[1,22,53,74,95,69,7,85,9,10,0,94,-9,22,95,9,7]

for i in range(len(list3)):
    for j in range(i+1,len(list3)):
        if list3[i]>list3[j]:
            list3[i],list3[j]=list3[j],list2[i]

print(list3)



# Question: Write a program to sort a list in descending order without using sort().
list3=[1,22,53,74,95,69,7,85,9,10,0,94,-9,22,95,9,7]

for i in range(len(list3)):
    for j in range(i+1,len(list3)):
        if list3[i]<list3[j]:
            list3[i],list3[j]=list3[j],list3[i]

print(list3)
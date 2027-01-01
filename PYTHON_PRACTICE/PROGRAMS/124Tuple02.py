# Question: Write a Python program to find the index of an element in a tuple without using the index() method.
t1=(4,2,34,5,5,6,678,8,9,775,45,34)
num=5

for i in range(len(t1)):
    if t1[i]==num:
        print(f"Index of {num} is : {i}")
        break


# Question: Write a Python program to check whether an element exists in a tuple without using the in operator.
t1=(4,2,34,5,5,6,678,8,9,775,45,34)
num=5
flag=True

for i in t1:
    if i==num:
        flag=True
        break

if flag:
    print("Element Found")
else:
    print("Element not found")


# Question: Write a Python program to reverse a tuple without using the reverse() function.
t1=(4,2,34,5,5,6,678,8,9,775,45,34)
t2=()
for i in range(len(t1)-1,-1,-1):
    t2+=(t1[i],)

print("Original tuple is : ",t1)
print("Reversed tuple is : ",t2)


# Question: Write a Python program to sort a tuple in ascending order without using the sort() method.
t1=(4,2,34,5,5,6,678,8,9,775,45,34)
t2=list(t1)

for i in range(len(t2)):
    for j in range(i+1,len(t2)):
        if t2[i]>t2[j]:
            t2[i],t2[j]=t2[j],t2[i]

result=tuple(t2)
print("Original tuple : ",t1)
print("Sorted tuple : ",result)


# Question: Write a Python program to convert a list into a tuple without directly using the tuple() function.
list1=[4,2,34,5,5,6,678,8,9,775,45,34]
t1=()

for i in list1:
    t1+=(i,)

print("List : ",list1)
print("Tuple : ",t1)


# Question: Write a Python program to convert a tuple into a list without directly using the list() function.
t1=(4,2,34,5,5,6,678,8,9,775,45,34)
list1=[]

for i in t1:
    list1+=[i]

print("Tuple : ",t1)
print("List : ",list1)


# Question: Write a Python program to remove duplicate elements from a tuple.
t1=(4,2,34,5,5,6,678,8,9,775,45,34)
t2=()

for i in t1:
    if i not in t2:
        t2+=(i,)

print("After removing duplicates : ",t2)


# Question: Write a Python program to find common elements between two tuples.
t1=(4,2,34,5,5,6,678,8,9,775,45,34)
t2=(34,5,775,34,12)
common=()

for i in t1:
    if i in t2 and i not in common:
        common+=(i,)

print("Common Elements : ",common)


# Question: Write a Python program to merge two tuples into a single tuple.
t1=(4,2,34,5,5,6,678,8,9,775,45,34)
t2=(34,5,775,34,12)

t3=t1+t2
print("Merged tuple : ",t3)


# Question: Write a Python program to find the second-largest element in a tuple without using the sort() or max() functions.
t1=(4,2,34,5,5,6,678,8,9,775,45,34,774)
largest=float('-inf')
sec_largest=float('-inf')

for i in t1:
    if i>largest:
        sec_largest=largest
        largest=i
    elif i>sec_largest and i!=largest:
        sec_largest=i

if sec_largest==float('-inf'):
    print("Second Largest not present")
else:
    print(f"Second largest is :",sec_largest)


# Question: Write a Python program to separate even and odd numbers from a tuple.
t1=(4,2,34,5,5,6,678,8,9,775,45,34,774)
even=()
odd=()

for i in t1:
    if i%2==0:
        even+=(i,)
    else:
        odd+=(i,)

print("Even : ",even)
print("Odd : ",odd)


# Question: Write a Python program to separate positive and negative numbers from a tuple.
t1=(4,2,-34,5,-5,6,678,-8,9,-775,45,34,-774)
positive=()
negative=()

for i in t1:
    if i>0:
        positive+=(i,)
    else:
        negative+=(i,)

print("Positive : ",positive)
print("Negative : ",negative)


# Question: Write a Python program to find unique elements from two tuples.
t1=(4,2,34,5,5,6,678,8,9,775,45,34)
t2=(34,5,775,34,12)
t3=()

for i in t1:
    if i not in t2 and i not in t3:
        t3+=(i,)

for j in t2:
    if j not in t1 and j not in t3:
        t3+=(j,)

print(t3)
# Question: Write a program to create a list of numbers from 1 to 10 using list comprehension.
list1=[i for i in range(1,11)]
print("List : ",list1)


# Question: Write a program to create a list of even numbers from 1 to 20 using list comprehension.
list1=[i for i in range(1,21) if i%2==0]
print("Even numbers : ",list1)


# Question: Write a program to create a list of odd numbers from 1 to 20 using list comprehension.
list1=[i for i in range(1,21) if i%2!=0]
print("Odd numbers : ",list1)


# Question: Write a program to create a list containing squares of numbers from 1 to 10.
list1=[i**2 for i in range(1,11)]
print("Squared Lists is : ",list1)


# Question: Write a program to create a list containing cubes of numbers from 1 to 10.
list1=[i**3 for i in range(1,11)]
print("Cube list is :",list1)


# Question: Write a program to create a list of numbers divisible by 5 from 1 to 100.
list1=[i for i in range(1,101) if i%5==0]
print("Numbers Divisible by 5 are : ",list1)


# Question: Write a program to convert all strings in a list into uppercase using list comprehension.
list1=['Shiva','SHRADDHA','vaishnavi','TaNmAY']
result=[i.upper() for i in list1]
print("Capitalized : ",result)


# Question: Write a program to extract vowels from a string using list comprehension.
str1="shivanisgod"
result=[i for i in str1 if i in 'aeiou']
print("Vowels : ",result)


# Question: Write a program to remove empty strings from a list using list comprehension.
list1=['Shiva','SHRADDHA','','vaishnavi','','TaNmAY']
result=[i for i in list1 if i!='']
print("Updated Lists is : ",result)


# Question: Write a program to create a list of positive numbers from an existing list.
list1=[-12,23,-3,4,45,5,-667,65,78,-89,9,0]
result=[i for i in list1 if i>0]
print("Positive numbers list is : ",result)


# Question: Write a program to replace negative numbers with zero using list comprehension.
list1=[-12,23,-3,4,45,5,-667,65,78,-89,9,0]
result=[i if i>0 else 0 for i in list1]
print("Positive numbers list is : ",result)


# Question: Write a program to create a list containing the first letter of every word.
list1=['Shiva','SHRADDHA','vaishnavi','TaNmAY']
result=[i[0] for i in list1]
print("Trimmed List is : ",result)


# Question: Write a program to flatten a nested list using list comprehension.
list1=[[10,20,30],
       [40,50,60],
       [70,80,90]]
result=[j for i in list1 for j in i]
print("Flattened list is : ",result)


# Question: Write a program to create a multiplication table using list comprehension.
num=5
result=[num*i for i in range(1,11)]
print("Table of 5 is : ",result)


# Question: Write a program to find common elements between two lists using list comprehension.
list1=[-12,23,-3,4,45,5,-667,65,78,-89,9,0]
list2=[5, 10, 15, 20, 25, 30, 35, 40, 45, 50]
result=[i for i in list1 if i in list2]
print("Common elements are : ",result)
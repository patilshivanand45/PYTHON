# Question: Use filter() to find even numbers from a list.
list1=[1,2,34,54,6,7,8,9,67,4,5,6,76,67,98,76]
even=list(filter(lambda num:num%2==0,list1))
print(even)


# Question: Use filter() to find odd numbers from a list.
list1=[1,2,34,54,6,7,8,9,67,4,5,6,76,67,98,76]
odd=list(filter(lambda num:num%2!=0,list1))
print(odd)


# Question: Use filter() to find positive numbers.
list1=[-12,-34,0, 45,56,-67,67,89,-89,0,34,52]
positive=list(filter(lambda num:num>0,list1))
print(positive)


# Question: Use filter() to find numbers greater than 50.
list1=[-12,-34,0, 45,56,-67,67,89,-89,0,34,52]
greater=list(filter(lambda num:num>50,list1))
print(greater)


# Question: Use filter() to find names starting with the letter A.
list1=['Aishwarya','Siddhi','amitabh','Vaishnavi','Riddhi']
op=list(filter(lambda name:name.startswith('a'),list1))
print(op)
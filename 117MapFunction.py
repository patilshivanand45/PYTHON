# Question: Use map() to find the square of every number in a list.
list1=[1,2,3,4,5,6,7,8,9,0]
sqr=list(map(lambda num:num*num,list1))
print(sqr)


# Question: Use map() to convert all numbers into strings.
list1=[1,2,3,4,5,6,7,8,9,0]
str1=list(map(str,list1))
print(str1)


# Question: Use map() to add 10 to every number in a list.
list1=[1,2,3,4,5,6,7,8,9,0]
sum=list(map(lambda num:num+10,list1))
print(sum)


# Question: Use map() to convert all names into uppercase.
list1=["shiva","siddhi","RIDDhi","vAISHNAVi"]
upper=list(map(str.upper,list1))
print(upper)
# Question: Write a lambda function to add two numbers.
add=lambda a,b:a+b
print("Addition : ",add(3,4))



# Question: Write a lambda function to find the square of a number.
sqr=lambda num:num*num
print("Square : ",sqr(5))


# Question: Write a lambda function to check whether a number is even or odd.
evenOdd=lambda num:"EVEN" if num%2==0 else "ODD"
print(evenOdd(44))


# Question: Write a lambda function to find the largest of two numbers.
largest=lambda a,b:a if a>b else b
print(largest(221,33))


# Question: Write a lambda function to check whether a number is positive, negative or zero.
number=lambda num:"POSITIVE" if num>0 else ("NEGATIVE" if num<0 else "ZERO")
print(number(45))
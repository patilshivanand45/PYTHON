# Question: Write a Python program to print the multiplication table and stop when the result exceeds 50.

num=int(input("Enter a number : "))

for i in range(1,11):
    result=num*i

    if result>50:
        break
    
    print(result)
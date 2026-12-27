# Question: Write a Python program to print the multiplication table of a number using a while loop.
num=int(input("Enter a number : "))
i=1

while i<=10:
    print(num," X ",i," = ",num*i)
    i+=1
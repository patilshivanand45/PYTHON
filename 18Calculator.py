# Question: Write a program to create a simple calculator.

num1=float(input("Enter 1st number : "))
num2=float(input("Enter 2nd number : "))
op=input("Enter a Operator (+,-,*,/) : ")

if op=="+":
    print(num1+num2)
elif op=="-":
    print(num1-num2)
elif op=="*":
    print(num1*num2)
elif op=="/":
    if num2!=0:
        print(num1/num2)
    else:
        print("Cannot divide by Zero")
else:
    print("Invalid Operator!!")
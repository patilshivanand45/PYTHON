# Question: Write a program to give electricity bill amount.

unit=float(input("Enter unit : "))

if unit<=100:
    print("Bill Amount : ",unit*7.5)
elif unit>=101 and unit<=500:
    print("Bill Amount : ",unit*10)
elif unit>500:
    print("Bill Amount : ",unit*15)
else:
    print("Enter Valid Units..")
# Question: Write a program to print tempareture message.

t=int(input("Enter the temprature : "))
if t<0:
    print("Freezing cold")
elif t>=0 and t<10:
    print("Very cold")
elif t>=10 and t<20:
    print("Cold")
elif t>=20 and t<30:
    print("Pleasent")
elif t>=30 and t<40:
    print("Hot")
else:
    print("Very Hot")
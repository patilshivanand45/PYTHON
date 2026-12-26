# Question: Write a Python program to keep accepting numbers until 0 is entered, then display their total.
total=0

while True:
    num=int(input("Enter a number(0 to STOP) : "))
    if num==0:
        break
    total+=num

print("Total : ",total)
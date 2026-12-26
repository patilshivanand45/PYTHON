# Question: Write a Python program to search for a number in a list using break.

numbers=[10,20,30,40,50,60,70,80,90,100]
search=int(input("Enter a number to search : "))

for i in numbers:
    if i==search:
        print("Match Found")
        break
else:
    print("No Match found")
# Question: Write a Python program to check whether a number is a palindrome.
num=int(input("Enter a number : "))
ognum=num
rev=0

while num>0:
    temp=num%10
    rev=rev*10+temp
    num//=10

if rev==ognum:
    print("Palindrome Number")
else:
    print("Not a Palindrome Number")
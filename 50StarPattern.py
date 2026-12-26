# Question: Write a Python program to print a diamond star pattern.
n=5

for i in range(1,n+1):
    print(" "*(n-i)+"* "*i)

for j in range(n-1,0,-1):
    print(" "*(n-j)+"* "*j)
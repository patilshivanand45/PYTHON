# Question: Write a Python program to print an inverted pyramid star pattern.
n=5

for i in range(n,0,-1):
    print(" "*(n-i)+"* "*i)
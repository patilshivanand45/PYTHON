# Question: Write a Python program to print a reverse triangle pattern of continuously increasing numbers.
n=1

for i in range(5,0,-1):
    for j in range(1,i+1):
        print(n,end=" ")
        n+=1
    print()
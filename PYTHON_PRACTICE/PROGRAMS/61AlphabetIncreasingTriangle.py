# Question: Write a Python program to print an alphabet triangle with increasing letters in each row.
for i in range(5):
    for j in range(i+1):
        print(chr(65+j),end=" ")
    print()
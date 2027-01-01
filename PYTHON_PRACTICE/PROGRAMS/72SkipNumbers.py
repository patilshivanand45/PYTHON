# Question: Write a Python program to skip negative numbers from a list.

numbers=[12,-34,45,56,-67,78,-89,90]

for i in numbers:
    if i<0:
        continue
    
    print(i)
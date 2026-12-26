# Question: Write a function to calculate the total of numeric keyword values.

def add(**kwargs):
    sum=0
    for value in kwargs.values():
        sum+=value

    print(f"sum is : {sum}")

add(a=12,c=23,f=45)
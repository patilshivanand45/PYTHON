# Question: Write a function to add any number of values using *args.

def add(*args):
    sum=0
    for i in args:
        sum+=i

    print(f"Sum of all is : {sum}")


add(1,2,3,4,5)
# Question: Write a function to find the average of any number of values.

def average(*args):
    sum=0
    
    for i in args:
        sum+=i

    avg=sum/len(args)

    print(f"Average is : {avg}")

average(1,2,3,4,5)
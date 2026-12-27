# Question: Write a function to find the largest number using *args.

def largest(*args):
    large=args[0]
    for i in args:
        if large>=i:
            continue
        else:
            large=i

    print(f"Largest is : {large}")


largest(12,23,45,67,89,65,43,21,99)
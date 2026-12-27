# Question: Write a function to separate even and odd numbers using *args.

def evenOdd(*args):
    even=[]
    odd=[]

    for i in args:
        if i%2==0:
            even.append(i)
        else:
            odd.append(i)

    print(f"Even are : {even}")
    print(f"Odds are : {odd}")

evenOdd(11, 22, 33, 44, 55, 66, -7, -8, 0)
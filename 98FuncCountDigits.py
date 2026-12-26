# Question: Write a function to count the digits of a number using a parameter.

# def digits():
#     num=int(input("Enter a number : "))

# Question: count=0
#     for i in str(num):
# Question: count+=1
    
# Question: print(f"Digits are : {count}")

# digits()





def digits(num):
 #   num=int(input("Enter a number : "))
    count=0

    while num>0:
        num=num//10
        count+=1

    print(f"Digits are : {count}")

digits(45567)
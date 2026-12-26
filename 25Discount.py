# Question: Write a Python program to calculate the discount and final amount based on the purchase amount.
amount=float(input("Enter amount : "))
if amount>=10000:
    discount=amount*0.5
elif amount>=5000 and amount<10000:
    discount=amount*0.25
elif amount>=2500 and amount<5000:
    discount=amount*.10
else:
    discount=0

final_amount=amount-discount
print("Discount : ",discount)
print("Final Amount is : ",final_amount)
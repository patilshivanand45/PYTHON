# Question: Write a Python program to calculate whether a transaction results in profit, loss, or no profit and no loss.
cp=float(input("Enter Cost price : "))
sp=float(input("Enter Selling price : "))

if sp-cp>0:
    print("Profit")
elif sp-cp<0:
    print("Loss")
else:
    print("No Profit, No Loss")
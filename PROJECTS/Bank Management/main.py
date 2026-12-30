import json
import random
import string
from pathlib import Path


class Bank:
    database='data.json'
    data=[]

    try:
        if Path(database).exists():
            with open(database,'r')as file:
                data=json.loads(file.read())
        else:
            print("No such file Exists...")

    except Exception as err:
        print(f"An error occured as {err}")


    @classmethod
    def __update(cls):
        with open(cls.database,'w')as file:
            file.write(json.dumps(Bank.data))

    @classmethod
    def __accountnogenerate(cls):
        alpha=random.choices(string.ascii_letters,k=3)
        num=random.choices(string.digits,k=1)
        spchar=random.choices("!@#$%^&*",k=1)
        id=alpha+num+spchar
        random.shuffle(id)
        return "".join(id)


    def createaccount(self):
        info={
            "name":input("Enter your name : "),
            "age":int(input("Enter your age : ")),
            "email":input("Enterr your email : "),
            "pin":int(input("Enter your pin : ")),
            "accountno": Bank.__accountnogenerate(),
            "balance":0
            }

        if info['age']<18 or len(str(info['pin']!=4)):
            print("You cannot create your account")
        else:
            print("Account Created Successfully...")

        for i in info:
            print(f"{i} : {info[i]}\n")
        print("Please note your Account Number...")

        Bank.data.append(info)
        Bank.__update()


    def depositmoney(self):
        accountno=input("Enter your account number : ")
        pin=int(input("Enter your pin : "))

        userdata=[i for i in Bank.data if i['accountno']==accountno and i['pin']==pin]

        if userdata==False:
            print("No such user found...")
        else:
            amount=int(input("Enter amount to deposit : "))
            if amount>1000 and amount<0:
                print("You can only deposit amount upto 10000")
            else:
                userdata[0]['balance']+=amount
                Bank.__update()
                print(f"{amount} deposited successfully...")


    def withdrawmoney(self):
        accountno=input("Enter your account number : ")
        pin=int(input("Enter your pin : "))

        userdata=[i for i in Bank.data if i['accountno']==accountno and i['pin']==pin]

        if userdata==False:
            print("No such user found...")
        else:
            amount=int(input("How much amount you want to withdraw : "))
            if amount<=userdata[0]['balance']:
                userdata[0]['balance']-=amount
                Bank.__update()
                print(f"{amount} withdrawn successfully...")
            else:
                print("Insufficient funds to withdraw...")


    def showdetails(self):
        accountno=input("Enter your account number : ")
        pin=int(input("Enter your pin : "))
        
        userdata=[i for i in Bank.data if i['accountno']==accountno and i['pin']==pin]
        
        if userdata==False:
            print("No such user found...")
        else:
            for i in userdata[0]:
                print(f"{i} : {userdata[0][i]}\n")
            print("Account details displayed successfully...")



    def updatedetails(self):
        accountno = input("Enter your account number : ")
        pin = input("Enter your pin : ")

        userdata = [i for i in Bank.data if i['accountno'] == accountno and str(i['pin']) == pin]

        if not userdata:
            print("No such user found...")
        else:
            print("You cannot change Age and Balance \nFill the details you want to change or Press Enter to skip...")

            newdata = {
                "name": input("Enter your new name : "),
                "email": input("Enter your new email : "),
                "pin": input("Enter your new pin : ")
            }

            if newdata["name"] == "":
                newdata['name'] = userdata[0]["name"]

            if newdata["email"] == "":
                newdata["email"] = userdata[0]["email"]

            if newdata["pin"] == "":
                newdata['pin'] = userdata[0]["pin"]
            else:
                if len(newdata['pin']) != 4 or not newdata['pin'].isdigit():
                    print("PIN must contain exactly 4 digits.")
                    return
                newdata['pin'] = int(newdata['pin'])

            newdata['age'] = userdata[0]["age"]
            newdata['accountno'] = userdata[0]["accountno"]
            newdata['balance'] = userdata[0]["balance"]

            for i in newdata:
                if newdata[i] == userdata[0][i]:
                    continue
                else:
                    userdata[0][i] = newdata[i]

            Bank.__update()
            print("Account details updated successfully...")



    
    def deleteaccount(self):
        accountno = input("Enter your account number : ")
        pin = input("Enter your pin : ")

        userdata = [i for i in Bank.data if i['accountno'] == accountno and str(i['pin']) == pin]

        if not userdata:
            print("No such user found...")
        else:
            check = input("Press Y to delete your account or else press N : ")

            if check == "N" or check == "n":
                print("Account not deleted...")
            elif check == "Y" or check == "y":
                Bank.data.remove(userdata[0])
                print("Account Deleted Successfully...")
            else:
                print("Invalid choice...")

            Bank.__update()



user=Bank()
print("---- MAHARASHTRA BANK ----")
print("Press 1 to create account :-- ")
print("Press 2 to deposit money :-- ")
print("Press 3 to withdraw money :-- ")
print("Press 4 to view account details :-- ")
print("Press 5 to update account details :-- ")
print("Press 6 to delete account :-- ")

choice=int(input("Enter your choice : "))

if choice==1:
    user.createaccount()

if choice==2:
    user.depositmoney()

if choice==3:
    user.withdrawmoney()

if choice==4:
    user.showdetails()

if choice==5:
    user.updatedetails()

if choice==6:
    user.deleteaccount()
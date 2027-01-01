# Question: Create a BankAccount class with a private balance variable. Provide methods to deposit, withdraw, and access the balance.
class BankAccount:
    def __init__(self,balance):
        self.__balance=balance

    def deposit(self,amount):
        self.__balance+=amount

    def withdraw(self,amount):
        if self.__balance>=amount:
            self.__balance-=amount
        else:
            print("Insufficient funds...")

    def get_balance(self):
        return self.__balance

account=BankAccount(5000)

account.deposit(5000)
print("Current Balance : ",account.get_balance())

account.withdraw(4000)
print("Current Balance : ",account.get_balance())

account.withdraw(12000)
print("Current Balance : ",account.get_balance())
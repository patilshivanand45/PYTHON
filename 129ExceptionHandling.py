# Question: Write a Python program to handle division by zero using try-except.
num1=int(input("Enter a number : "))
num2=int(input("Enter another number : "))

try:
    result=num1/num2
    print("Result: ",result)

except ZeroDivisionError:
    print("Cannot Divide by Zero!!!")


# Question: Write a Python program to handle multiple exceptions.
num1=int(input("Enter a number : "))
num2=int(input("Enter another number : "))

try:
    result=num1/num2
    print("Result: ",result)

except ValueError:
    print("Please! Enter valid number")

except ZeroDivisionError:
    print("Cannot Divide by Zero!!!")

except Exception as err:
    print("Error : ",err)


# Question: Write a Python program using try-except-else-finally.
num1=int(input("Enter a number : "))
num2=int(input("Enter another number : "))

try:
    result=num1/num2

except ZeroDivisionError:
    print("Cannot Divide by Zero!!!")

else:
        print("Result: ",result)

finally:
    print("Program Executed Successfully...")


# Question: Write a Python program to raise an exception if the age is less than 18
age=int(input("Enter your age : "))

try:
     if age<18:
          raise ValueError("Age must be above 18")
     print("Eligible to Vote...")

except ValueError as err:
     print("Error : ",err)


# Question: Write a Python program to create a custom exception for insufficient bank balance.
class InSufficientBalanceError(Exception):
    pass

balance=5000

try:
    withdrawl=int(input("Enter amount to withdraw : "))
    if balance>withdrawl:
        balance-=withdrawl
        print("Withdrawl Successfull...")
        print("Remaining Balance : ",balance)

    else:
        raise InSufficientBalanceError("Insufficient Balance!!")

except Exception as err:
    print("Error : ",err)


# Question: Write a Python program to validate a password using exception handling.
password=input("Enter password : ")

try:
    if len(password)<8:
        raise ValueError("Password must be at least 8 characters..")
    if not any(ch.isdigit() for ch in password):
        raise ValueError("Password should contain al least 1 Digit..")
    if not any(ch.isupper() for ch in password):
        raise ValueError("Passowrd should contain at least 1 Uppercase Character..")
    if not any(ch.islower() for ch in password):
            raise ValueError("Passowrd should contain at least 1 lowercase Character..")

    print("Password successfully...")

except Exception as err:
     print("Error: ",err)


# Question: Write a Python program to repeatedly accept integers until valid input is entered.
while True:
    try:
        num=int(input("Enter a number : "))
        print("Valid number : ",num)
        break

    except Exception as err:
        print("Error : ",err)


# Question: Write a Python program to handle file-not-found errors.
try:
    file = open("data.txt", "r")

    content = file.read()
    print(content)

    file.close()

except FileNotFoundError:
    print("File does not exist")
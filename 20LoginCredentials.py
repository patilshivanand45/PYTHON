# Question: Write a program to chehck if login credintials are correct or not.

uname=input("Enter Username : ")
passwd=input("Enter Password : ")

if uname=="admin":
    if passwd=="12345":
        print("Login Successfull...")
    else:
        print("Invalid Password!!")
else:
    print("Invalid Username!!")
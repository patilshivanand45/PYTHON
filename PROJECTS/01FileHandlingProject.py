from pathlib import Path
import os

def readfileandfolder():
    path=Path('')
    items=list(path.rglob('*'))
    for i, item in enumerate(items):
        print(f"{i+1}:{items}")

def createfile():
    try:
        readfileandfolder()
        name=input("Please enter filename : ")
        p=Path(name)

        if not p.exists():
            with open(p,"w")as file:
                data=input("Enter what you want to write in file : ")
                file.write(data)
            print("FILE CREATED SUCCESSFULLY...")
        else:
            print("FILE ALREADY EXISTS...")
    
    except Exception as err:
        print(f"An error occured as :{err}")


def readfile():
    try:
        readfileandfolder()
        name=input("Enter filename to read file : ")
        p=Path(name)

        if p.exists and p.is_file():
            with open(p,'r')as file:
                data=file.read()
                print(data)
            print("FILE READ SUCCESSFULLY...")
        else:
            print("FILE DOES NOT EXISTS...")

    except Exception as err:
        print(f"An error occured as :{err}")


def updatefile():
    try:
        readfileandfolder()
        name=input("Enter filename to update file : ")
        p=Path(name)

        if p.exists() and p.is_file():
            print("Press 1 for changing the name of your file : ")
            print("Press 2 for overwriting your file : ")
            print("Press 3 for appending content in your file : ")
            res=int(input("Enter your response : "))

            if res==1:
                new_name=input("Please enter new file name : ")
                p2=Path(new_name)
                p.rename(p2)
                print("FILE RENAMED SUCCESSFULLY...")

            if res==2:
                with open(p,'w')as file:
                    data=input("Enter data to overwrite inn file : ")
                    file.write(data)
                print("DATA OVERWRITTEN SUCCESSFULLY...")

            if res==3:
                with open(p,'a')as file:
                    data=input("Enter data to append in the file : ")
                    file.write(" "+data)
                print("DATA APPENED SUCCESSFULLY...")

    except Exception as err:
        print(f"An error occured as {err}")


def deletefile():
    try:
        readfileandfolder()
        name=input("Enter file name to delete : ")
        p=Path(name)

        if p.exists() and p.is_file():
            os.remove(p)
            print("FILE REMOVED SUCCESSFULLY...")
        else:
            print("NO SUCH FILE EXISTS...")

    except Exception as err:
        print(f"An error occured as {err}")


print("Press 1 for Creating a file : ")
print("Press 2 for Reading a file : ")
print("Press 3 for Updating a file : ")
print("Press 4 for Deleting a file : ")

check=int(input("Enter your choice : "))

if check==1:
    createfile()

if check==2:
    readfile()

if check==3:
    updatefile()

if check==4:
    deletefile()
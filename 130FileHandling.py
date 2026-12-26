# Question: Write a Python program to create a file and write data into it.
with open("File1.txt",'w+') as file:
    file.write("Hello! This is Shiva..")
    result=file.read()

print(result)


# Question: Write a Python program to read the contents of a file.
with open('file1.txt','r') as file:
    result=file.read()

print(result)


# Question: Write a Python program to append data to an existing file.
with open('file1.txt','a')as file:
    file.write(" You are Welcome..")

with open('file1.txt','r')as file:
    result=file.read()

print(result)


# Question: Write a Python program to count the number of lines, words and characters in a file.
with open('file1.txt','r')as file:
    result=file.read()

lines=result.splitlines()
words=result.split()
characters=len(result)

print("Lines : ",len(lines))
print("Words : ",len(words))
print("Characters : ",characters)


# Question: Write a Python program to copy the contents of one file into another file.
with open('file1.txt','r')as source:
    result=source.read()

with open('file2.txt','w')as destination:
    destination.write(result)

with open('file2.txt','r')as file:
    view=file.read()

print(view)
print("Copied Successfully")


# Question: Write a Python program to find the longest word in a text file.
with open('file1.txt','r')as file:
    result=file.read().split()

longest=max(result,key=len)if result else ""

print("Longest word : ",longest)
print("Length : ",len(longest))


# Question: Write a Python program to search for a particular word in a file.
with open('file1.txt','r')as file:
    result=file.read().split()

# for i in result:
#     if i=="You":
# Question: print("Match Found")
#         break
# else:
# Question: print("Match not found")
result="Match found" if "You" in result else "Match not found"
print(result)


# Question: Write a Python program to check whether a file exists.
import os

file="file1.txt"

if os.path.exists(file):
    print("File Exist")
else:
    print("File does not Exist")


# Question: Write a Python program to delete a file.
import os

file="file322.txt"

if os.path.exists(file):
    os.remove(file)
    print("File Deleted Successfully...")
else:
    print("File not found..")
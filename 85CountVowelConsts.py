# Question: Write a Python program to count vowels and consonants in a string.

str=input("Enter a string :")
vowels=0
consonants=0

str=str.lower()

for i in str:
    if str.isalpha():
        if i in "aeiou":
           vowels+=1
        else:
          consonants+=1

print("Vowels :",vowels)
print("Consonants :",consonants)
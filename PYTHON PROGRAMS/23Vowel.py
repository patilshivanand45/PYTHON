# Question: Write a Python program to check whether an entered character is a vowel or consonant.
char=input("Enter a character : ").lower()

if char in ("aeiou"):
    print("It's a Vowel")
else:
    print("It's a Consonant")
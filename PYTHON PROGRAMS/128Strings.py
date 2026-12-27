# Question: Write a Python program to count the number of characters in a string without using len().
string=input("Enter a string : ")
count=0

for i in string:
    count+=1

print(f"Number of characters are : {count}")


# Question: Write a Python program to count vowels and consonants in a string.
string=input("Enter a string : ")
vowels=0
consonants=0

for i in string.lower():
    if i in 'aeiou':
        vowels+=1
    else:
        consonants+=1

print(f"Number of Vowels are : {vowels}")
print(f"Number of Consonants are : {consonants}")


# Question: Write a Python program to count uppercase and lowercase characters in a string.
string=input("Enter a string : ")
upper=0
lower=0

for i in string:
    if i.isupper():
        upper+=1
    else:
        lower+=1

print(f"Number of Upper characters are : {upper}")
print(f"Number of Lower characters are : {lower}")


# Question: Write a Python program to count digits, alphabets and special characters in a string.
string=input("Enter a string : ")
digit=0
alphabets=0
special_char=0

for i in string:
    if i.isdigit():
        digit+=1
    elif i.isalpha():
        alphabets+=1
    else:
        special_char+=1

print(f"Number of Digits are : {digit}")
print(f"Number of Alphabets are : {alphabets}")
print(f"Number of Special characters are : {special_char}")


# Question: Write a Python program to find the first non-repeating character in a string.
string=input("Enter a string : ")
string=string.lower()

for i in string:
    if string.count(i)==1:
        print(f"first non-repeating character is : {i}")
        break
else:
    print(f"No non-repeating character Found")


# Question: Write a Python program to find the first repeating character in a string
string=input("Enter a string : ")
string=string.lower()
repeat=""

for i in string:
    if i in repeat:
        print(f"first repeating character is : {i}")
        break
    repeat+=i
else:
    print(f"No repeating character Found")


# Question: Write a Python program to remove duplicate characters from a string while preserving their order.
string=input("Enter a string : ")
new_string=""

for i in string:
    if i not in new_string:
        new_string+=i

print(f"Original string: {string}")
print(f"After Removing Duplicates : {new_string}")


# Question: Write a Python program to check whether two strings are anagrams.
str1=input("Enter first string: ").lower()
str2=input("Enter second string: ").lower()

if sorted(str1)==sorted(str2):
    print("Anagram")
else:
    print("Not Anagram")


# Question: Write a Python program to reverse the order of words in a sentence without reversing individual words.
string=input("Enter a sentence: ")
words=string.split()

result = " ".join(words[::-1])

print("Reversed sentence:", result)


# Question: Write a Python program to find the frequency of each word in a sentence.
string=input("Enter a sentence: ")
words=string.lower().split()
frequency = {}

for word in words:
    frequency[word] = frequency.get(word, 0) + 1

print("Word Frequency:", frequency)


# 
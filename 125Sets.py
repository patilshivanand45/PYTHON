# Question: Write a Python program to demonstrate set creation, accessing elements,
# adding single and multiple elements, removing elements using 
# Question: remove(), discard(), and pop(), and finding the length of a set.

s1 = {1, 2, 3, 3, 45, 5, 6, 7, 78, 9}
print("Original Set:", s1)

print("Accessing Set Elements:")
for i in s1:
    print(i)

s1.add(12)
print("After Adding Single Element:", s1)

s1.update([12, 23, 4, 5, 6, 7])
print("After Adding Multiple Elements:", s1)

s1.remove(3)
print("After Removing Element using remove():", s1)

s1.discard(5)
print("After Removing Element using discard():", s1)

s1.pop()
print("After Removing Element using pop():", s1)

print("Length of Set:", len(s1))
# Question: Write a Python program to find the key with the maximum value in a dictionary.
marks = {
    "Rahul": 85,
    "Amit": 92,
    "Sneha": 78,
    "Priya": 95
}

max_key = None
max_value = float("-inf")

for key, value in marks.items():
    if value > max_value:
        max_value = value
        max_key = key

print("Highest Scorer:", max_key)
print("Marks:", max_value)


# Question: Write a Python program to find the key with the minimum value in a dictionary.
marks = {
    "Rahul": 85,
    "Amit": 92,
    "Sneha": 78,
    "Priya": 95
}

min_key = None
min_value = float("inf")

for key, value in marks.items():
    if value < min_value:
        min_value = value
        min_key = key

print("Lowest Scorer:", min_key)
print("Marks:", min_value)


# Question: Write a Python program to calculate the total and average of dictionary values.
marks = {
    "Maths": 85,
    "Science": 90,
    "English": 80,
    "Python": 95
}

total = 0
count = 0

for value in marks.values():
    total += value
    count += 1

average = total / count

print("Total:", total)
print("Average:", average)


# Question: Write a Python program to merge two dictionaries and add values of common keys.
dict1 = {
    "apple": 10,
    "banana": 20,
    "mango": 30
}

dict2 = {
    "apple": 15,
    "banana": 25,
    "orange": 40
}

result = dict1.copy()

for key, value in dict2.items():
    if key in result:
        result[key] += value
    else:
        result[key] = value

print(result)
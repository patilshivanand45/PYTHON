# Question: Write a Python program to create an iterator from a list and access its elements using next().
list1=[1,2,3,4,5]
it=iter(list1)

print(next(it))
print(next(it))
print(next(it))
print(next(it))
print(next(it))


# Question: Write a Python program to iterate through all elements of a list using iter() and next() with a while loop.
list1=[1,2,3,4,5]
it=iter(list1)

while True:
    try:
        print(next(it))

    except StopIteration:
        break
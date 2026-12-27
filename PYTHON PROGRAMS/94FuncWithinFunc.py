# Question: Write a function that calls another function.

def greet():
    print("Hello!!")

def name():
    greet()
    print("Hello! This is Shiva")

name()
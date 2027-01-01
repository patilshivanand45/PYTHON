# Create a Book class with a price attribute. Overload the + operator to add the prices of two books.
class Book:
    def __init__(self,price):
        self.price=price

    def __add__(self,other):
        return self.price+other.price

b1=Book(1000)
b2=Book(2000)
total=b1+b2

print("Total price:"total)
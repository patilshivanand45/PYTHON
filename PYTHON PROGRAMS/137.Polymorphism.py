# Question: Create different classes Dog, Cat, and Cow with the same method sound(). Call the method using a loop.
class Dog:
    def sound(self):
        print("Dog barks...")

class Cat:
    def sound(self):
        print("Cat meows...")

class Cow:
    def sound(self):
        print("Cow moos...")

a=Dog()
b=Cat()
c=Cow()

a.sound()
b.sound()
c.sound()
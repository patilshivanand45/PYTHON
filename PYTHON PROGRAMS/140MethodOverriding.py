# Question: Create a parent class Animal with a method sound(). Override this method in Dog and Cat classes.
class Animal:
    def sound(self):
        print("Animals has different sound...")

class Dog(Animal):
    def sound(self):
        print("Dog barks...")

class Cat(Animal):
    def sound(self):
        print("Cat meow...")

a=Animal()
b=Dog()
c=Cat()

a.sound()
b.sound()
c.sound()
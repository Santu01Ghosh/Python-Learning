# Inheritance: Building Upon Existing Classes
# Inheritance is like a family tree. A child class (or subclass) inherits traits (attributes and methods) from its parent class (or superclass). This allows you to create new classes that are specialized versions of existing classes, without rewriting all the code.

# or

# Inheritance is a fundamental concept in object-oriented programming (OOP) that allows a class (called a child or derived class) to inherit attributes and methods from another class (called a parent or base class). 

# class Animal :     # Parent class(Super class)
#     def __init__(self,name):
#         self.name = name
#     def speak(self):
#         print("Animal Sound")

# class Dog(Animal):  # This is how inheritance works in python
#     def speak(self):
#         print("Bhauu")

# # a = Animal("Dog")
# # a.speak()

# d = Dog("Chiku")
# d.speak()



# super(): Inside a child class, super() lets you call methods from the parent class. This is useful when you want to extend the parent's behavior instead of completely replacing it. It's especially important when initializing the parent class's part of a child object.


class Animal :     # Parent class(Super class)
    def __init__(self,name):
        self.name = name
    def speak(self):
        print("Animal Sound")

class Dog(Animal):  # This is how inheritance works in python
    def speak(self):
        super().speak()   # We're using speak() function from parent class by using 'super()'
        print("Bhauu")


d = Dog("Chiku")
d.speak()


class Bird(Animal):
    def __init__(self, name , span):
        super().__init__(name)
        self.span = span

my_bird = Bird("Star",5)
print("My bird name is : ",my_bird.name)
print("My bird's lifespan  : ",my_bird.span)
        
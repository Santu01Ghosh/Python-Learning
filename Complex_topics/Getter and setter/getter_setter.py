# Getters and Setters
# In object-oriented programming, getters and setters are methods used to control access to an object's attributes (also known as properties or instance variables). They provide a way to encapsulate the internal representation of an object, allowing you to validate data, enforce constraints, and perform other operations when an attribute is accessed or modified. While Python doesn't have private variables in the same way as languages like Java, the convention is to use a leading underscore (_) to indicate that an attribute is intended for internal use.

# Using getters and setters helps:

# Encapsulate data and enforce validation: You can check if the new value meets certain criteria before assigning it.
# Control access to "private" attributes: By convention, attributes starting with an underscore are considered private, and external code should use getters/setters instead of direct access.
# Make the code more maintainable: Changes to the internal representation of an object don't necessarily require changes to code that uses the object.
# Add additional logic: Logic can be added when getting or setting attributes.

class Person:
    def __init__(self, name):
        self._name = name  # Convention: underscore (_) denotes a private attribute.

    def get_name(self):
        return self._name

    def set_name(self, new_name):
        self._name = new_name 

p = Person("Alice")
print(p.get_name())  # Alice
p.set_name("Bob")
print(p.get_name())  # Bob 


# Using @property (Pythonic Approach)
# Python provides a more elegant and concise way to implement getters and setters using the @property decorator. This allows you to access and modify attributes using the usual dot notation (e.g., p.name) while still having the benefits of getter and setter methods.

class Person:
    def __init__(self, name):
        self._name = name

    @property
    def name(self):  # Getter
        return self._name

    @name.setter
    def name(self, new_name):  # Setter
        self._name = new_name 

p = Person("Alice")
print(p.name)  # Alice (calls the getter)

p.name = "Bob"  # Calls the setter
print(p.name)  # Bob
 
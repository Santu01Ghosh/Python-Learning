# Instance and class attributes
# Class vs. Instance Attributes:
# Class Attributes: These are shared by all objects of the class. Like species in our Dog class. All dogs belong to the same species. They are defined outside of any method, directly within the class.

# Instance Attributes: These are specific to each individual object. name and breed are instance attributes. Each dog has its own name and breed. They are usually defined within the __init__ method.


# Constructors in Python
# The Constructor: Setting Things Up (__init__)
# The __init__ method is special. It's called the constructor. It's automatically run whenever you create a new object from a class.

# What's it for? The constructor's job is to initialize the object's attributes – to give them their starting values. It sets up the initial state of the object.

class Employee:
    company = "Samsung"  # This is Class Attribute

    def __init__(self, name, age, salary,company):
        self.name = name  # create an instance attribute of name 'name' and assign it with 'name'
        self.age = age
        self.salary = salary
        self.company = company


    def get_salary(self):
        return self.salary
    
    def get_info(self):
        print(f"Employee's name is {self.name}, and his/her age {self.age} and salary is {self.salary} and he/she working at {self.company}")
   
# e1 = Employee("Sneha Paul", 21, 25153)
# print(e1.get_info())
    
# e3 = Employee("Rittima", 22, 55300)
# print(e3.get_info())

e3 = Employee("Mohan", 32, 155300,"Mercedes")
print(e3.get_info())
print(e3.company) # Whenever instance attribute present that's time instance value will print and it not present class variable will print
    
# But if this situation if we want to print our class company particularly :
print(Employee.company)


# Object introspection 
print(dir(e3))
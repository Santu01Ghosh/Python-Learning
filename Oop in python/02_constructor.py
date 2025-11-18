# Constructors in Python
# The Constructor: Setting Things Up (__init__)
# The __init__ method is special. It's called the constructor. It's automatically run whenever you create a new object from a class.

# What's it for? The constructor's job is to initialize the object's attributes – to give them their starting values. It sets up the initial state of the object.

class Employee:

    def __init__(self, name, age, salary):
        self.name = name  # create an instance attribute of name 'name' and assign it with 'name'
        self.age = age
        self.salary = salary

    def get_salary(self):
        return self.salary
    
    def get_info(self):
        print(f"Employee's name is {self.name}, and his/her age {self.age} and salary is {self.salary}")
   
e1 = Employee("Sneha Paul", 21, 25153)
print(e1.get_info())

e2 = Employee("Santu Ghosh", 25, 89800)
print(e2.get_info())
    
e3 = Employee("Rittima", 22, 55300)
print(e3.get_info())
    
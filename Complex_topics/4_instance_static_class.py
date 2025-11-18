class Employee :
    company = "Deloitte"
    def __init__ (self,name,salary):
        self.name = name
        self.salary = salary

    #Instance method(defaul) :
    def employee_info(self):
        print (f"Employee name is {self.name} and Salary is {self.salary}")

# When to Use @staticmethod
# You use it when:
# The method logic does not depend on object (self) or class (cls) data.
# Example: utility functions like math operations, string formatting, validation, etc.
# For code organization.
# Keep related helper functions inside the class even if they don’t use class data.
# Improves readability and structure.
# When a function conceptually belongs to a class.
# Example: A Circle class might have a static method to calculate area from radius.

    @staticmethod
    def add(a,b):
        print(f"a+b = {a+b}")

# When to Use @classmethod
# When you need to modify class-level variables.
# When you want to create alternate constructors for flexible object creation.
# When behavior depends on the class itself, not a particular object.
    @classmethod
    def change_company(cls,new_company):
        cls.company = new_company

e1 = Employee("Sujan",56466)
e1.employee_info()

e1.add(5,3)
e1.change_company("TCS")
print(e1.company)

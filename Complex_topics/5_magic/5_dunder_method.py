# Python Magic methods are the methods starting and ending with double underscores '__'. They are defined by built-in classes in Python and commonly used for operator overloading. 

class Employee :
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def __str__(self):
        return f"Employee name is {self.name} and salary is {self.salary}"
    
    def __len__(self):
        return len(self.name)

e1 = Employee("Arjun", 45879)
print(e1.name, e1.salary)
print(str(e1))
print(len(e1))
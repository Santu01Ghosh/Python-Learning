# Operator overloading by dunder/magic method :
# Operator Overloading means giving extended meaning beyond their predefined operational meaning. For example operator + is used to add two integers as well as join two strings and merge two lists. It is achievable because '+' operator is overloaded by int class and str class. You might have noticed that the same built-in operator or function shows different behavior for objects of different classes, this is called Operator Overloading. 

class vector:
    def __init__(self,x,y):
        self.x = x
        self.y = y

    def __add__(self,other):
        return (self.x + other.x , self.y + other.y)
    
    def __sub__(self,other):
        return (self.x - other.x , self.y - other.y)
    
    def __mul__(self,other):
        return (self.x * other.x , self.y * other.y)
    
    def __str__(self):
        return f"Vector : ({self.x}, {self.y})"

v1 = vector(2,6)
v2 = vector(10,27)
v3 = v1 + v2
print(v3)

v4 = v2-v1
print(v4)

v5 = v1*v2
print(v5)

print(str(v4))

v7 = vector("Santu" , "Rittima")
print(v7)
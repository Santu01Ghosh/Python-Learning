# The special syntax *args allows us to pass any number of positional (non-keyword) arguments to a function. These arguments are collected into a tuple, which means we can loop through them or use them with built-in functions.

# This is useful when you don’t know in advance how many values will be passed.

def add(*args):
    total = 0
    for i in args:
        total+= i
    return total

print(add(45,87,41,20,64,21,3,7,1000,9,149,52,60,40,63,69))
def decorator(func):
    def wrapper():
        print("I'm here to execute a function.")
        func()
        print("I executed this function.")
    return wrapper

@decorator
def greet():
    print("Hello Good Evening")
    
greet()


# we can add @decorator with our real function and instead of doing below things we can follow above things 👆
# p = decorator(greet)
# p()
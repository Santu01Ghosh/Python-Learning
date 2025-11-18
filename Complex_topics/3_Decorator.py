def decorator(func):
    def wrapper(*args , **kwargs):
        print("Before Execution ")
        result = func(*args,**kwargs)
        print("After Execution")
        return result
    return wrapper




@decorator
def add(a,b):
    return a+b

print(add(5,6))
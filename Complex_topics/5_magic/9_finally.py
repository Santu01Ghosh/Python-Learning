# finally executes all the time , it does'nt matter whether there is any error in try block or not :

def divide(a,b) :
    try:
        c =  a/b
        print(c)
        return c
    
    except (ZeroDivisionError,ValueError,TypeError) as e:
        print(f"Some error occured : {e}")
        return None

    finally:
        print("Finally always executed")

a = int(input("Enter 1st number :"))
b = int(input("Enter 2nd number :"))
divide(a,b)

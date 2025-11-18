# Using else and finally
# else: The else block is optional and is executed only if no exception occurs within the try block. It's useful for code that should run only when the try block succeeds.
# finally: The finally block is also optional and is always executed, regardless of whether an exception occurred or not. It's typically used for cleanup operations, such as closing files or releasing resources.


while True :
    a = int(input("Enter 1st number :"))
    b = int(input("Enter 2nd number :"))

    try :
        c = a / b 
        print(f"The division is : {c}")

    except (ZeroDivisionError,ValueError) as e:
        print(f"Some error occured : {e}")

    # else executed when there is no error in try block if there is any error so except block will excuted 
    else :
        print("We handled this")
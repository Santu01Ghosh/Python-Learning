# Exception Handling and Custom Errors
# Exceptions are events that occur during the execution of a program that disrupt the normal flow of instructions. Python provides a robust mechanism for handling exceptions using try-except blocks. This allows your program to gracefully recover from errors or unexpected situations, preventing crashes and providing informative error messages. You can also define your own custom exceptions to represent specific error conditions in your application.

# while True :
#     a = int(input("Enter 1st number :"))
#     b = int(input("Enter 2nd number :"))

#     try :
#         c = a / b 
#         print(f"The division is : {c}")

#     except ValueError:
#         print("There is some value error occured")

#     except ZeroDivisionError:
#         print("Don't divide by zero brother/sister.")

#     except Exception as e:
#         print("Some error occured",e)


# we can also raise an exception :
while True:
    def div(a,b):
        if(b==0):
            raise ZeroDivisionError("Don't divide using 0")
        return a/b 

    try:
        a = int(input("Enter 1st number :"))
        b = int(input("Enter 2nd number :"))
        result = div(a,b)
        print("result :",result)
    except Exception as e :
        print("Some error occured",e)
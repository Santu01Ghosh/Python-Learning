num = int(input("Enter any number: "))
while(num>5):   
    try :
        a = int(input("Enter the first number :"))
        b = int(input("Enter the second number :"))

        print("What kind of operation do you want to perform. press + for addition\npress - for subtraction\npress * for multiplication\npress / for division")
        o = input("Enter operation: ")
        match o:
            case "+":
                print(f"The result is = {a+b}")
            case "-":
                print(f"The result is = {a-b}")
            case "*":
                print(f"The result is = {a*b}")
            case "/":
                print(f"The result is = {a/b}")

    except Exception as e:
        print("Enter valid value of a and b")

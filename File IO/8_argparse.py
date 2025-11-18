# The argparse module makes it easy to write user-friendly command-line interfaces. The program defines what arguments it requires, and argparse will figure out how to parse those out of sys.argv. The argparse module also automatically generates help and usage messages. The module will also issue errors when users give the program invalid arguments.

import argparse

parser = argparse.ArgumentParser(description="Very simple calculator")
parser.add_argument("n1",type=float,help="First Number")
parser.add_argument("n2",type=float,help="Second Number")
parser.add_argument("operation", choices=["add","mul","sub","div"], help="Operation")

args = parser.parse_args()
# print(args)
try :
    if(args.operation == "add"):
        print(f"The result : {args.n1 + args.n2}")

    elif(args.operation == "sub"):
        print(f"The result : {args.n1 - args.n2}")
        
    elif(args.operation == "mul"):
        print(f"The result : {args.n1 * args.n2}")

    elif(args.operation == "div"):
        print(f"The result : {args.n1 / args.n2}")
except ZeroDivisionError:
    print("Don't divide by zero")

    



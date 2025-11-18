# Match Case Statements in Python
# What is Match-Case?
# Match-case is a new feature introduced in Python 3.10 for pattern matching.
# It simplifies complex conditional logic.

a = int(input("Enter a lucky number : "))

match a:
    case 1:
        print("You won a charger")
    case 3 :
        print("You won a brand new phone")
    case 6: 
        print("You won a car")
    case 9:
        print("You won a brush")
    case _:
        print("Better luck next time")


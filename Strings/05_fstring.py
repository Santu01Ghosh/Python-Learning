# String Formatting and f-Strings
# Introduction
# String formatting is a powerful feature in Python that allows you to insert variables and expressions into strings in a structured way. Python provides multiple ways to format strings, including the older .format() method and the modern f-strings.

# Using .format() Method
# The .format() method allows inserting values into placeholders {}:


print("Old format rule :")
sentence = "Hey {} you are a great man , you own {} INR rupees car."
a="Santu"
a1 = 7000000
b="Rangan"
b1 = 4000000
c="Saikat"
c1=2000000

s =sentence.format(b,b1)
print(s)


print("Now its time for fstring :")
print(f"hey {a}, you are aweosome you won {a1} rs.")
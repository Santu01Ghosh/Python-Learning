# String Methods and Functions
# Introduction
# Python provides a variety of built-in string methods and functions to manipulate and process strings efficiently.

# Common String Methods

name = "santu ghosh" # strings are immutable (Original strings never going to change)

a = len(name)
print(a)
print(name.upper())
print(name.lower())
print(name.title())
print(name.capitalize())


print("Removing Whitespaces :")
text = "  hello world  "
print(text.strip())  # Output: "hello world"
print(text.lstrip()) # Output: "hello world  "
print(text.rstrip()) # Output: "  hello world"


print("Find and Replace :")
text = "Python is fun"
print(text.find("is"))   # Output: 7 (Returns index of first occurence)
print(text.replace("fun", "awesome"))  # Output: "Python is awesome"


print("Splitting and Joining : ")
text = "apple,banana,orange"
fruits = text.split(",")
print(fruits)  # Output: ['apple', 'banana', 'orange']

new_text = " - ".join(fruits)
print(new_text)  # Output: "apple - banana - orange"


print("Checking string properties :")
text = "Python123"
print(text.isalpha())  # Output: False
print(text.isdigit())  # Output: False
print(text.isalnum())  # Output: True
print(text.isspace())  # Output: False
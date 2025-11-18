# String Slicing and Indexing
# Introduction
# In Python, strings are sequences of characters, and each character has an index. You can access individual characters using indexing and extract substrings using slicing.

# String Indexing
# Each character in a string has a unique index, starting from 0 for the first character and -1 for the last character.

text = "Hello, Python!"
print(text[0:5])   # Output: Hello (result will come 0 to 4)
print(text[:5])    # Output: Hello (same as text[0:5]) (Replace the first empty number as 0)
print(text[7:])    # Output: Python! (from index 7 to end) (Replace the last empty number as (n-1))
print(text[::2])   # Output: Hlo yhn (skip 2-1 = 1 charachter)
print(text[-6:-1]) # Output: ython (negative indexing)
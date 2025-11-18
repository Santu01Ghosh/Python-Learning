# A Regular Expression or RegEx is a special sequence of characters that uses a search pattern to find a string or set of strings.

# It can detect the presence or absence of a text by matching it with a particular pattern and also can split a pattern into one or more sub-patterns.

import re

s = 'Santu.com: A Computer science portal for students computer'
# match = re.search(r'portal', s)
# print("Starting index :",match.start())
# print("Ending index :",match.end())

# matches = re.findall("com",s,re.IGNORECASE) # case - insensitive search
# print("Matches :",matches)

# for substitue any text
new_s = re.sub("computer","Laptop",s)
print("NEW TEXT IS : ",new_s)
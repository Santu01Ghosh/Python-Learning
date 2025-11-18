# Sets and Set Methods
# Sets are unordered, unique collections (no duplicates).

s = {3,45,12,56,12} # it removes 12 by default becuse it does'nt support duplicate values
print(s,type(s))

print("Methods in sets :")
s = {34,25,12,89,73}
s.add(52)
s.remove(34)
print(s)
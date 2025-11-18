print("List methods :")
print("And we discussed before that lists are changable or mutable we can change by performing some methods  :")

marks = [12,15,14,9,19.5,9]
marks2 = [56,85,74,61]
marks.append(30) # this will change the list and add this value at the end of list
print("For removing last element from list :")
marks.pop()
marks.extend(marks2)
c = marks.count(9)
print(c)
ind = marks.index(19.5)
print("Index of \'19.5' is : ",ind)
marks.insert(2,99) # (index,value)
marks.remove(74)
marks.reverse() # for reverse the whole list
print(marks)
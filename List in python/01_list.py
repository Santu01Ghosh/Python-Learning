# Introduction to Lists
# Lists are ordered, mutable (changeable) collections of items.
# list can store multiple data types even we can store another list into a list.
marks = [54, 67, 82, 91, 94, 72, 49]
mixed_value = [73, "Passed", False, 4.9]
print(marks)
print(mixed_value)

# for accessing list elements : we have to use index value.
print(marks[4])
print(mixed_value[2])


print("we can also do slicing in list :")
print(marks[4:]) 
print(mixed_value[:2]) # (ends with (2-1))
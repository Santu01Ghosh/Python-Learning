# Dictionaries and Dictionary Methods
# Dictionaries store key-value pairs and allow fast lookups.

marks = {"Santu" : 80, "Saikat" : 70, "Souvik" : 65}

print(marks,type(marks))
print(marks["Souvik"])

#we can also change the content of dictionary :
marks["Santu"] = 30
print(marks)

print("For print all the keys :")
print(marks.keys())
print(marks.values())

for key, value in marks.items() :
    print(f"{key} = {value}")

marks.pop("Saikat")
print(marks)


print("Dictionary Comprehensions :")
table_of_10 = {i: 10*i for i in range(1,11)}
print(table_of_10)
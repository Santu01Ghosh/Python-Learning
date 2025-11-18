# list = []
# x = 5
# for i in range(1,11):
#     list.append(x*i)

# instead of using above method we can use list comprehension :
list = [5*i for i in range(1,11)]

print(list)
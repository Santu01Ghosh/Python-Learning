# map() function in Python applies a given function to each element of an iterable (list, tuple, set, etc.) and returns a map object (iterator). It is a higher-order function used for uniform element-wise transformations, enabling concise and efficient code.

l = [5,15,48,12,3,9,71,61,18,10]

# def square(a):
#     return a*a

# print(list(map(square,l)))

# when we need a short, throwaway function, we can use lambda func :
print(list(map(lambda x:x*x, l)))

# adding 2 list's values using map() ----
l1 = [1,2,3,4]
l2 = [5,6,7,8]

print(list(map(lambda x,y : x+y ,l1,l2 )))


# from a list fetch only words first alphabet ----

fruits = ["Banana", "Jackfruit", "Pineapple", "Grapes", "Goava", "Watermellon", "Mango"]
print(list(map(lambda x : x[0], fruits)))
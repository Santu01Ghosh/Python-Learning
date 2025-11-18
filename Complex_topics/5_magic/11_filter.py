# filter() function is used to extract elements from an iterable (like a list, tuple or set) that satisfy a given condition. It works by applying a function to each element and keeping only those for which function returns True.

#1. print only or store only even nums by using filteration :
l = [10,15,24,9,17]

# def traverse(n):
#     if n%2==0:
#         return True
#     else :
#         return False
    
# print(list(filter(traverse,l)))

# when we need a short, throwaway function we can use lambda() func.
res = filter(lambda x:x%2==0, l)
print(list(res))

#2. Transforming data and then store by using filteration :
l1 = [10,15,24,9,17]

a = filter(lambda x : x%3 == 0, l1)
b = map(lambda x : x+15 , a)
print(list(b))

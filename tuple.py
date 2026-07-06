tup = (1,5,6) # initialisation
print(type(tup),tup) 
tup1 = (6,7,8)
tup2 = tup + tup1 # this we can do

#Note 
# functions = count(),index()
# index(value,from,to) i.e it finds index of value in between from and to ,from and to are also index not value
# tuples are unchangeble
'''t = (1)
print(type(t)) # it will give int
t = (1,)
print(type(t)) # it will give tuple
'''
# how to change tuple ?
tup = (1,2,3)
l = list(tup)
l.append(4)
tup = tuple(l)
print(tup)


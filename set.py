# it can give unordered output
# set doesn't allow duplicate values
s = {1,2,3,4,2}
print(s) # ouput = 1,2,3,4 

# Note 
p ={}
print(type(p)) # output = dict
p = set()
print(type(p)) # output = set

# methods of sets
# uniun
s1 = {1,2,5,6}
s2 = {3,6,7}
print(s1.union(s2))
s1.update(s2) # s1 is changed to uniun of s1 and s2
print(s1)

# intersection
s1 = {1,2,5,6}
print(s1.intersection(s2))
s1.intersection_update(s2) # s1 is changed to intersection of s1 and s2
print(s1)

# symmetric difference (values tha are not common = union - intersection)
s1 = {1,2,5,6}
print(s1.symmetric_difference(s2))

# difference or difference_update(elements that are only present in a set and not present in both the set)
s1 = {1,2,5,6}
print(s1.difference(s2))
print(s2.difference(s1))

# isdisjoint() (there is no intersection between two sets)
print(s1.isdisjoint(s2))

# issuperset() (is all elements of set s2 are present in s1 or not)
print(s1.issuperset(s2))

# issubset()
print(s1.issubset(s2))

# add() 
s1.add(4)
print(s1)

# update() (if you want to add more than 1 items)
# we have seen it above

# remove()/discard()
# the main differnce in remove and discard , if we use remove to remove an element which is not present in 
# set then  remove will give error and discard will not
s1.remove(4)
print(s1)

# pop()
item = s1.pop() # it removes a random item from set
print(item)

# clear() to delete whole elements in the set
s1.clear()

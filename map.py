# map()
# syntax : map(function,list/something iterable argument)
# to apply the function on every element

def cube(x):
    return x*x*x

l = [1,2,4,6,8,9]
newl = list(map(cube,l))
print(newl)

# filter()
def filter_function(a):
    return a>4
newnewl = list(filter(filter_function,l))
print(newnewl)

from functools import reduce

numbers = [1,2,3,4,5,6,7]

sum = reduce(lambda x,y:x+y,numbers)
print(sum)
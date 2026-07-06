# docstrings are written just above function body

def square(n):
    '''Takes in a number n, returns the square of n'''
    print(n*n)

square(5)
print(square.__doc__) # output = Takes in a number n, returns the square of n

# PEP 8 = python enhancement proposol
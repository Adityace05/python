# factorial
def factorial(n):
    if(n == 0 or n == 1):
        return 1
    else:
        return n*factorial(n-1)
    

print(factorial(4))
    
# fibonachi
def fibonachi(n):
    if(n == 0):
        return 0
    elif(n == 1):
        return 1
    else:
        return fibonachi(n-1) + fibonachi(n-2)
    
print(fibonachi(7))
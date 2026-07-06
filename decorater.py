def greet(fx):
    def mfx(*args,**kwargs): # *args , **kwargs = take arguments as tuple and dict resp.
        print("Good Morning")
        fx(*args,**kwargs)
        print("Thank You")
    return mfx
    
# @greet

def hello():
    print("Hello World!")

def add(a,b):
    print(a+b)

# greet(hello)()
# greet(add)(1,2)
hello()
add(1,2)
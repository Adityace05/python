# Note for private: '__'
    #    for protected :'_'

#private
class Employee:
    def __init__ (self):
        self.__name = "Aditya" # '__' makes name private

a = Employee()
#print(a.__name) #Gives error as it's private
print(a._Employee__name) #Now we can access it

# protected 
class Student:
    def __init__(self):
        self._name = "Aditya"
    def _funName(self):
        return "CodeWithAdi"
    
class Subject(Student):
    pass

obj = Student()
obj1 = Subject()
# calling by object of Student class
print(obj._name) # access
print(obj._funName()) # access

# calling by object of subject class
print(obj1._name) # access
print(obj1._funName()) # access






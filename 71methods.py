# dir() : returns all atributes and methods(including dunder methods) available for object 
x = [1,2,3]
print(dir(x))

# __dict__
class person:
    def __init__(self , name, age):
        self.name = name
        self.age = age

p = person("John", 30)
print(p.__dict__)

# help()
# :help() function is used to get help documentation for an object, including a description of its attributes and methods
print(help(person))
print(help(str))
#child class with multiple parrent class
  
class Employee:
    def __init__(self, name):
        self.name = name

    def show(self):
        print(f"The name is {self.name}")

class Dancer:
    def __init__(self, dance):
        self.dance = dance

    def show(self):
        print(f"The dance is {self.dance}")

class DancerEmployee(Employee, Dancer):
    def __init__(self, dance, name):
        self.name = name
        self.dance = dance    

o = DancerEmployee("kathak","Shivani")
print(o.name)
print(o.dance)
o.show() # it calls that parent class which written firstly i.e Employee
print(DancerEmployee.mro()) #mro = method resolutin order
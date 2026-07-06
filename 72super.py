class Employee:
    def __init__(self,name,id):
        self.name = name
        self.id = id

class Programmer(Employee):
    def __init__(self,name,id,lang):
        super().__init__(name,id)
        self.lang = lang

Aditya = Employee("Aditya Khade","430")
harry = Programmer("HArry", "2354", "Python")
print(Aditya.name)
print(harry.name)
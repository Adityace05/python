class Employee:
    def __init__(self, name):
        self.name = name
    def __len__(self):
        return len(self.name)



e = Employee("Harry")
print(e.name)
print(len(e)) #__len__
    # Go in emp.py





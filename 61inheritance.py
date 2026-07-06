class Employee:
    def __init__(self, name, id):
        self.name = name
        self.id = id

    def showDetails(self):
        print(f"The name of employe : {self.id} is {self.name}")


class Praogrammer(Employee):  # inheritance
    def showLanguage(self):
        print("The default language is python")


e = Employee("Aditya", 40)
e.showDetails()
d = Praogrammer("Harry", 41)
d.showDetails()
d.showLanguage()

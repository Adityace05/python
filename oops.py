# Note 
# Everything is public in python
class person:
    companyname = "Apple" # class variable
    def __init__(self,n,o): # constructor
        print("Hey, I am a person")
        self.name = n 
        self.occ = o
    def info(self): #self = wo object jiske liye ye function call kiya ja rha hai
        print(f"{self.name} is a {self.occ}")


a = person("Aditya","developer")
b = person("Divya","HR")
a.info()
b.info()

# a.name = "Shubham"
# a.occupation = "Accountant"
# b.name = "Ritika"
# b.occupation = "HR"

# a.info()
# b.info()
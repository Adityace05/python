class Bird:
    def fly(self):
        return "Bird"
    
class pen:
    def __init__(self, name):
        self.name = name
    def fly(self):
        return f"my pen {self.name}"
    
bird = Bird()
#print(bird.fly())
Peg = pen("aditya")
print(bird.fly())
print(Peg.fly())
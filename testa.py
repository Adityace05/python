class Student: 
    def __init__(self, m, cg):
        self.marks = m
        self.cgpa =  cg

    def pri(self):
        print(self.marks, self.cgpa)

    def yon(self):
        if self.marks > 70 and self.cgpa >= 8:
            print("You will get a good job with good salary")
        elif self.marks > 50 and self.marks < 70 and self.cgpa >= 8 :
            print("You will get job but lower package")
        elif self.marks > 70 and self.cgpa > 7 and self.cgpa < 8 :
            print("You will get job but package will depend on your skills")
        else:
            print("You will not get job")

s = Student(76, 8.1)
k = Student(67, 7.8)
s.yon()
k.yon()
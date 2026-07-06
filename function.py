def calMean(a,b):
    mean = (a*b)/(a+b)
    print(mean)

def islessor(a,b):
    pass # i.e i will do it later

a = 2
b = 3
calMean(a,b)

def average(*numbers): # here numbers is a tuple
    sum = 0
    for i in numbers:
        sum = sum + i
    print("average of numbers is: ",sum/len(numbers))

average(1,2,3,4,5)

def name(**name): #dictionary
    print("Hello",name["fname"],name["mname"],name["lname"])

name(mname = "Buchanam",lname = "Barnes", fname = "james")
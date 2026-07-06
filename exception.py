# a = input("Enter the no: ")
# print("Multiplication tabke of {a} is")

# try: #it will continue program even if error is occured
#     for i in range(1,11):
#         print(f"{int(a)}x{i} = {int(a)*i}")
# except:
#     print("invalid input!")

# print("End of program")
def funct1():
 try:
    num = int(input("Enter a no: "))
    a = [2,3]
    print(a[num])
 except ValueError:
    print("it is not integer")
 except IndexError:
    print("Index Error") 

 finally:
    print("I am always exicuted")  #yeh hamesha run hoga even if we return something in try or except

x = funct1()
print(x)
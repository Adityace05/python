a = int(input("Enter your age: "))

if(a>18):
    print("you can drive") # indentation is needed for if-else , for multiline same indentation needed
elif(a == 18):
    print("you are adult now")
else:
    print("you cannot drive")
    print("you are adult now")


# else with for/while loop
# 1)
for i in range(5):
    print(i)
else:
    print("sorry")

# output = 1,2,3,4,5  sorry

# 2)
for i in range(5):
    print(i)
    if i == 4:
        break

else:
    print("sorry")

# output = 1,2,3,4   
# it will not print sorry becase for loop is broke not comleted

# short hand if else
 
a = 3300
b = 330
print("A") if a>b else print("=") if a == b else print("B")
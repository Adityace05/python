# dictionary is as same as map in c++
dic = {
 #key: value (seperated by quama) 
    1:"Aditya",
    2:"Santosh",
    3:"khade"
}

print(dic[1])
print(dic[2])
print(dic[3])
# print(dic[4]) # error
print(dic.get(4)) # output = none

# how to access keys
print(dic.keys())

# how to access values
print(dic.values())
# or
for key in dic.keys():
    print(dic[key])

# want to access key value pairs
print(dic.items())

for key,value in dic.items():
    print(key)
    print(value)

# Methods of dictionary
ep1 = {122:45, 123:89, 567:69, 670:69}
ep2 = {222:67, 566:90}

ep1.update(ep2) #to copy all items of ep2 in ep1
print(ep1)
# ep1.clear() # to delete all items in ep1
# ep1.pop(122) # deletes 122:45
# ep1.popitem() #deletes last item of dict
# del ep1 # it deletes ep1

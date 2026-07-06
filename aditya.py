# x=10
# y=20
# print(f"the sum of x and y is {x+y}")
# #strip
# print("###hello world###".strip('#'))
# print(" ###hello world###".strip('#'))
# print("hello world".strip('ldoh'))
# print("   hello world   ".lstrip())
# print("   hello world   ".rstrip())
# str='I am Aditya '
# print(str.lstrip('I am'))

# #split
# print ("hello$I$am$Aditya".split('$',maxsplit=2))

# #join()
# l1=['H','e','l','l','o']
# print(''.join(l1)) #seperater.join(string name)
# l2=['I','am','Aditya']
# print(' '.join(l2))
# l3={'name':'Aditya','Country':'India'}
# print(' and '.join(l3))

# replace()
# syntax: strint.replace('oldstring','newstring',count)

# s='I love to eat bananas'
# k=s.replace('bananas','mango',1)
# print(k)

# #upper()method
# #syntax: string.upper()
# print("hello!,i am Aditya".upper())

# #lower()method
# #syntax: string.lower()
# print("hello!,i am Aditya".lower())

# #capitalize()method
# #syntax: string.capitalize()
# print("hello!,i am Aditya".capitalize())

# #isupper()method
# #return True if all characters are in uppercase,otherwise false
# #syntax: string.isupper()

# print("Hello Friends ".isupper())

# #islower()method
# #return True if all characters are in lowercase,otherwise false
# #syntax: string.islower()
# print("Hello Friends ".islower())

# #isalpha()method
# #returns True if all characters are alphabet(a-z or A-z)
# #syntax: string.isalpha()
# print("heloo2".isalpha())
# print("Hello I am Aditya".isalpha())

# #isnumeric()method
# #returns True if all characters are numbers(0-9)
# #syntax: string.isnumeric()
# print("1234 4235".isnumeric())
 
# #isalnum()method
# #returns True if all characters are alphanumeric(a-z or A-z or 0-9)
# #syntax: string.isalnum()
# print("aditya1234".isalnum())


# #count()method 
# #syntax:string.count(sub,starting index,ending index)
# print("I love fruits.Fruits make me healthy".count('fruits'))

# #find()method
# #note it returns first index of occurence of subtring(will return -1 if sub is not present)
# #syntax: string.find(sub,starting index,ending index)
# print("python is a beutilful language".find('b'))
# print("python is a beutilful language".find('b',1,5))


# #rfind()method
# #returns last occurence of the substring
# #string.rfind(sub,start,end)
# print("python is a beutilful language".find('e'))
# print("python is a beutilful language".find('e',1,5))

# #index()method
# #same as find()method (differnce is if the substring is not found, it raises an exception(value error))
# #syntax:string.index(sub,start,end)
# print("python is a beutilful language".index('e'))
# #print("python is a beutilful language".index('e',1,5))

# #rindex()method
# #same as rfind()method (differnce is if the substring is not found, it raises an exception(value error))
# #syntax:string.rindex(sub,start,end)
# print("python is a beutilful language".rindex('e'))
# #print("python is a beutilful language".rindex('e',1,5))

# #implicit type conversion
# #RULE OF CONVERSION: Lower data types can be converted to higher date type.
# #ex,
# sum=5+10.87
# print(sum)
 

#  #Explicit type conversion using int()/float()/str()
#  #Refers to conversion of object of one type to integer type
#  #syntax: int(value,base)
# #ex,
# x='110'
# print(type(x))
# x=int(x)
# print(type(x))
# x=int(x,2)#base is 2 therefore it converted 110 to binary no. 6
# print(f"value of x :{x}")

# #id()function
# #syntax:id(object_name)
# str="Hello"
# print(id(str))

# #is operator/is not operator
# x=10
# y=10
# print(x is y) #if both have same id's , it will return true

# # note (is and ==)
# # a = 4
# # b = "4"
# # print(a is b) output = True ,compares exact location of object in memory
# # print(a == b) output = True ,compares value
# # a = [1,2,3]
# # b = [1,2,3]
# # output = False , True ,when creating list python creates same list at differnt memmory locations and list is mutable
# # in case of a tuple as it is immutable output will be True, True






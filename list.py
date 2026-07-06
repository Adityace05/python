# # LIST
# # list can contain multiple data types

# # list comprehension
# lst = [i for i in range(4)]
# print(lst)

# lst = [i*i for i in range(10) if i%2 == 0]
# print(lst)
# l = [1,5,3,2,7,4]
# j = [9,8,7]
# print(l.sort()) # sort in ascending order
# print(l.sort(reverse = True)) #sort in decending order note 'T' of True is capital here
# print(l.reverse()) #reverse the list
# print(l.index(5)) # returns the index of 1st occurence of 5
# print(l.count(1)) # returns no. of occurece of 1
# n = l + j # we can add two lists


# #Note
# # wrong way of copy
# m = l # it will point m to the same memmory location
# m[0] = 0
# print(l) # output = [0,5,3,2,7,4]
# # right way
# k = l.copy()
# k[0] = 0
# print(l) # output = [1,5,3,2,7,4]


# #append()method
# #add an item at the end of the list.
# #syntax: list.append(value)
# languages = ['c','cpp','java']
# languages.append('python')
# print(languages)

# #insert()method
# #add an item at a specific location
# #syntax: list.insert(position,value)
# languages = ['c','cpp','java']
# languages.insert(0,'python')
# print(languages)

# #extend()method
# #add all items of one list to another list
# #syntax: list1.extend(list2)
# languages = ['c','cpp','java']
# more=['pthon','javascript']
# languages.extend(more)
# print(languages)  # output = ['c','cpp','java','pthon','javascript']


# #input a list using loops
# n=int(input('Enter the number of elements:'))
# number = []
# for i in range(n):
#     x= int(input())
#     number.append(x)
# print(number)

# #input a list using split()method
# number = input('Enter the numbers with spaces between them:').split()


# #for loop
# #syntax: for i in range(0,n):

# #accepting a list using split() and for loop
# n=int(input('Enter the number of elements:'))
# number=input('Enter the numbers:').split()
# print(number)

# for i in range(0,n):
#     number[i]=int(number[i])
# print(number)

# #changing multiple items in list
# list=['1','2','3','4']
# list[2:4]=['6','7','8']
# print(list) # 1,2,6,7,8


# #remove()methosd
# li=['1','2','3']
# li=li.remove('2')

# #pop()method
# #remove an item at the specific index,also returns the removed item
# #if the index is not specified then it removes last item
# #syntax:list.pop(index)
# list = ["1", "2", "3", "4"]
# print(list.pop()) # returns last element

# #remove an item using del keyword
# list = ['1','2','3']
# del list[0]
# print(list)

# #clear()method
# #can empty the list
# #syntax:list.clear()

# # something.join(list) # it convers list to string
# # ex: '_'.join(list)

name = "Adityakhade"
# # length of string
# # syntax: len(str)
# print(len(name))


# # slicing
# # syntax: str[starting idx: ending idx + 1]
# # if starting idx is nothing then compiler will automatically consider it to 0
# # if ending idx is nothing then compiler will automatically consider it to len
# # if any idx is negative then compiler will automatically consider it as len + idx  ex, idx = -1 then len-1
# print(name[3:5])  # ty
# print(name[:5])   #Adity
# print(name[3:])   #tyakhade
# print(name[0:-2])   # name[0:9]  also name[-1,-3] == name[10,8] it is invalid

# # printing of multiline string
# mul = '''I am 
# Aditya khade'''
# print(mul)

# # /Node strings are immutable but some changes we can do are as follow

# print(name.upper()) # converts to uppercase
# print(name.lower()) # converts to lowercase

# # rstirp
# # work to remove character from last of the string 
# # syntax: str.rstrip(character)
# str = "!!aditya!!!!!!!!"
# print(str.rstrip('!'))  #prints !!aditya

# # replace()
# # work to replace string
# # syntax: str.replace(str1,other string)
# str1 = "my name is Aditya"
# print(str1.replace("Aditya","Audi")) # my name is Audi

# # split()
# # syntax: str.split(character)
# # converts string to list elements seperated by character
# print(str1.split(" ")) # output:- ['my', 'name', 'is', 'Aditya']

# # capitalize()
# # syntax: str.capitalize
# # capitalize the first letter of first word of a statement and converts any other letter to lowercase
# print(str1.capitalize()) # My name is aditya

# # center()
# # syntax: str.centre(no. of spaces + length of string)
# print(len(name))
# print(name.center(50))

# # count(character)
# # syntax: str.count(character)
# # count the how many times the character/string prensent in string
# print(str1.count("Aditya"))

# # endswith()
# # it's a bool data typed function returns true if string end with other string
# # /syntax: str.endswith("string") or str.endswith("string",starting idx, endidx-1)
# str2 = "Welcome to console !!!"
# print(str2.endswith("!!!"))   #True
# print(str2.endswith("to",4,10)) #False

# # startswith()
# print(str2.startswith("wel"))

# # find()/index()
# # retruns 1st occurence idx of substr if substr exists else find() returns -1 and index() gives error
# print(str2.find("to"))
# print(str2.find("how"))
# # print(str2.index("how")) gives error

# # isalnum()/isalpha()/islower()/isupper
# # returns true if str consists of alphanumeric characters else returns false
# str3 = "dieless34"
# print(str3.isalnum())

# # isprintable()
# str4 = "I am aditya\n"
# print(str4.isprintable()) # returns false because "\n" is not printable
# print(str4) # prints only printable chara

# # isspace()
# # returns true only if string consists of only spaces
# str5 = "       "
# print(str5.isspace())

# # istitle()
# # returns true if 1st chara of each word in string is capital,if any other chara is capital then returns false
# str6 = "My Name Is Aditya"
# print(str6.istitle())

# # title()
# # converts 1st chara of each word in string to capital,converts other char to small letter
# print(str1.title())

# # swapcase()
# # to change case of string that all uppercase coverts to lower and viseversa
# print(str1.swapcase())
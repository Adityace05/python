# note
# we need to close the file.
# 'r' mode is default i.e open('filename') it will work for read
# 'r' for read , 'w' for write and 'a' for append
# 'x' for create ,this mode create file and gives error if file exists
# 'rt' to open the file like a text file is as same as 'r'
# 'rb' used to handle binary files (images,pdfs,etc).


# # Reading a file
# f = open('adi.txt','r')
# text = f.read()
# print(text)
# f.close()

# # writing to file
# f = open('adi2.txt','w')
# f.write("Hello ,World!\n")
# f.close()

# # appending
# f = open('adi2.txt','a')
# f.write("Hello ,World!\n")
# f.close()

# # without closing
# with open('adi2.txt','a') as f:
#     f.write("Hi , myself Aditya\n")

# readlines()
f = open('adi3.txt','r')
i = 0
while True:
    i = i+1
    line = f.readline()
    if not line:
        break
    m1 = line.split(",")[0]
    m2 = line.split(",")[1]
    m3 = line.split(",")[2]

    print(f"Marks of students {i} in maths is: {m1}")
    print(f"Marks of students {i} in chem is: {m2}")
    print(f"Marks of students {i} in physics is: {m3}")
    print(line)

# writelines()
f = open('adi4.txt','w')
line =  ["line 1\n","line 2\n", "line 3"]
f.writelines(line)
f.close()

# seek() and tell()
with open('file.txt','r') as f:
    print(type(f))
    # move to 10th byte in the file
    f.seek(10) #reading starts from 11th character
    print(f.tell()) #tell() funct returns the current position within the file in bytes,usefull for tracking the location in file
    # read the next 5 bytes
    data = f.read(5)
    print(data)

# truncate()
with open('sample.txt','w') as f:
    f.write("hello world")
    f.truncate(5) #it converts file to the size 5

with open('sample.txt','r') as f:
    print(f.read())




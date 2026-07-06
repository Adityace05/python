name = "aditya"

for i in name:
    print(i)

for i in range(5):# range(x) means i<x
    print(i)

# range(start,end+1,steps) 

# while loop
i = 0
while(i<3):
    print(i)
    i = i+1

# enumerate # to use index and value at same time 
marks = [12,23,34,98,45,56,67,78]
for index , mark in enumerate(marks): # 1stly write index and then value
    print(mark)
    if(index == 3):
       print("Audi, Awesome!")

# for index , mark in enumerate(marks , start = 1): # to start the indexing from 1
# generator generate the values on the fly
def my_generator():
    for i in range(5):
        yield i  # yield is used to create genretor


gen = my_generator()
print(next(gen))  # 0
print(next(gen))  # 1
print(next(gen))  # 2

for j in gen:
    print(j)

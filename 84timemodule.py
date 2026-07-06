import time
# time.time()
# time.sleep()
# time.strftime()
# time.localtime()


# def usingWhile():
#     while i<50000:
#         i = i+1
#         print(i)

# def usingFor():
#     for i in range(50000):
#         print(i)

# init = time.time()
# usingFor()
# t1 = time.time()-init
# init = time.time()
# usingWhile()
# print(t1)
# print(time.time()-init)
               
print(4)
time.sleep(3)
print("This is printed after 3 seconds")

t = time.localtime()
formatted_time = time.strftime("%Y-%m-%d %H:%M:%D", t)
print(formatted_time)


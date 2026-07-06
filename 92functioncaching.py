# Function caching is a technique for improving the performance of a program by storing the result of a function call so that you can reuse the result instead of recomputing them every time the functon called.

from functools import lru_cache
import time


@lru_cache(maxsize=None)
def fx(n):
    time.sleep(3)
    return n * 5


print(fx(20))
print("done for 20")
print(fx(2))
print("done for 2")
print(fx(6))
print("done for 6")

# it will memoise
print(fx(20))  # it know the value of 20 so it will not take time
print("done for 20")
print(fx(2))
print("done for 2")
print(fx(6))
print("done for 6")

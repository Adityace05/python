# Multithreading is a technique in programming that allows multiple threads of execution to run concurrently within a single process. In python, we can use the threading module to implement multithreading
import threading
import time
from concurrent.futures import ThreadPoolExecutor


def func(seconds):
    print(f"Sleeping for {seconds} seconds")
    time.sleep(seconds)
    return seconds


def main():
    time1 = time.perf_counter()  # time for performance
    # func(4)
    # func(2)
    # func(1)
    # time2 = time.perf_counter()
    # print(time2-time1) # output = 7

    t1 = threading.Thread(target=func, args=[4])
    t2 = threading.Thread(target=func, args=[2])
    t3 = threading.Thread(target=func, args=[1])

    t1.start()
    t2.start()
    t3.start()

    t1.join()
    t2.join()
    t2.join()
    # calculating time
    time2 = time.perf_counter()
    print(time2 - time1)  # output = 4 beacause it print just after start
    # all three start simultan eously


def pooingDemo():
    with ThreadPoolExecutor() as executor:
        # future1 = executor.submit(func, 3)
        # print(future1.result())
        # future2 = executor.submit(func, 2)
        # print(future2.result())
        # future3 = executor.submit(func, 3)
        # print(future3.result())
        l = [3, 4, 5, 6]
        result = executor.map(func, l)
        for result in results:
            print(result)

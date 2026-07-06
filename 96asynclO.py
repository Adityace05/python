# Asynchronous I/O or aync for short, is a programming pattern that allows for high performance I/O
# operations in a occurent ans non-blocking manner.

import time
import asyncio


async def function1():
    await asyncio.sleep(1)
    print("func 1")


async def function2():
    await asyncio.sleep(1)
    print("funct 2")


async def function3():
    await asyncio.sleep(4)
    print("func 3")


async def main():

    L = await asyncio.gather(  # functions will run simultaneously
        function1(), function2(), function3()
    )
    print(L)
    # task = asyncio.create_task(function1()) # jb bhi function1() ko run hone ka time milega vo hoga
    # # await function1()
    # await function2()
    # await function3()


asyncio.run(main())

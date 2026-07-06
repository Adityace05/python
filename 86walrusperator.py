# python 3.8
# it you to assign a value to a variable withing an expression.
# This can be useful when you need to use a value multple times in a loop , nut don't want to repeat the calculation

happy = False
print(happy)
print(happy := True)

# Aam zindagi
# foods = list()
# while True:
#     food = input("What food doyou like?:")
#     if food == "quit":
#         break
#     foods.append(food)

# Mentos zindagi
foods = list()
while (food := input("What food doyou like?:")) != "quit":
    foods.append(food)

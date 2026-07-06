x = int(input("Enter x: "))

match x:# there is no break function in this so if any condition matches it stops there
    case 0:
        print("x is zero")
    case 4:
        print("case is 4")
    case _ if x == 90:  # default case
        print("60")
    case _ if x != 80:  # default case
        print(x)
    case _:  # default case
        print(x)


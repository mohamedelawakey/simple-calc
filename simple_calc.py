def simple_calc(num_1: int, num_2: int) -> None:
    num_1 = int(input("please enter number 1: "))
    num_2 = int(input("please enter number 2: "))

    print("-" * 50)
    print(num_1, "+", num_2, "=", num_1 + num_2)
    print(num_1, "*", num_2, "=", num_1 * num_2)
    print(num_1, "-", num_2, "=", num_1 - num_2)
    
    if num_2 == 0:
        print("Sorry, you can't divide by zero")
    else:
        print(num_1, "/", num_2, "=", num_1 / num_2)
    
    print("-" * 50)

# test function
num1, num_2 = 0, 0
simple_calc(num1, num_2)

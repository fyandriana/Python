
""" asks the user for two numbers.
    Store the numbers in two variables, num1 and num2
    display the nature of the numbers and
    output some math calculation """
def getNumbers():
    num1 = int(input("Enter Number 1: "))  #  get first input
    num2 = int(input("Enter Number 2: "))  #  get second input

    #  1st check numbers and display the nature of it
    if  num1 > 0 and num2 > 0:
        print("2 positive numbers")
    elif num1 < 0 and num2 < 0:
        print("2 negative numbers")
    elif num1 > 0 and num2 < 0:
        print("num1 is positive, num2 is negative")
    elif num1 < 0 and num2 >0:
        print("num1 is negative, num2 is positive")

    # 2nd check of numbers
    if num1 > 0 or num2 > 0:
        print("One number is positive")
    elif num1 <0 or num2 < 0:
        print("One number is negative")

    #  output some math calculation
    print("\nAddition Result: %r" % (num1 + num2))
    print("Substraction Result: %r " % (num1 - num2))
    print("Multiplication Result: %r " % (num1 * num2))
    if num2 != 0: # avoid division by 0
        print("Division Result: %5.4f " % (num1 / num2))
    else:
        print("num2 is 0, cannot divide by 0")

#  call the function
getNumbers()
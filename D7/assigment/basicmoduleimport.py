#importing a custom module that is not from the core python library
#basically saying import all from basicmodule.py
from basicmodule import *

# validNumber = False
amounts = []
wrong = 0
while True: # validNumber == False:
    to_continue = askQuestion("Do you want to format a price? Y/N : ", {'y','n'},'Invalid option')
    # end program if the user does not wish to format price
    if to_continue.lower() == 'n':
        break
    amount = input("Enter the price you would like formatted: ")

    #This is a try/catch block.
    #If we anticipate errors (like in converting something to a number that
    #isnt a number, or opening a file that doesnt exist, we can "catch"
    #these problems which are exceptions that the computer doesn't know
    #how to handle. This gives the code a way out without having to crash
    #and start again.
    try:        
        amount = float(amount)
        amounts.append(amount)

        #if the input is not a number, the code execution won't get this far.
        #we can't convert text strings to numbers automatically.
        #the line that would get us out of the loop doesn't run, and instead
        #the code in the exception area runs.
        # validNumber = True #could use "break" here instead of switch variable
    except Exception as ex:
        #If the input was not a number, we will end up here
        #having caught the exception and keeping the loop going
        #until the input is right.
        print("Input must be a number.\nException: %s" %(ex))
        wrong +=1
        # validNumber = False

print("You entered %d good prices and %d wrong inputs" % (len(amounts), wrong))
print('Total Amount of your prices is $%4.2f' % sum(amounts))
#4.99 will stay at 4.99. 4.998 or more (4.9999) rounds to 5

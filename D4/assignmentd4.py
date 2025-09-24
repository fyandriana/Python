# Part 1.
# Create an array to hold names.
# Allow the user to put in 5 guesses at a secret name
# Create a variable secretname that holds a secret name
from fileinput import filename


# Create a function that uses a loop to go through each name.
# Check to see if the element in the array matches the secret name value.
# if it does, break out of the loop.
# return true if the secret name was found,
# false if not found. Name the function "checkNameGuesses(guesses, secretname)"
#
# Part 2.
# Create a function that uses a loop to output
# each name in the list in reverse order from last element to first.
# write these results to a file.
# Call this function "reverseNamesAndWriteToFile(names)"

def notEmptyInput(prompt_text) -> str:
    """ prevent empty input value """
    input_value = ''
    while not len(input_value):
        input_value = input(prompt_text)
    return input_value


def checkNameGuesses(guesses: list, secretname: str) -> bool:
    for name in guesses:
        if name == secretname:
            return True  # breaking the loop and returning true
    return False


def reverseNamesAndWriteToFile(names: list, filename: str):
    # open and create file in write mode if doesn't exist
    file = open(filename, 'w+')
    print('Your reversed names: ')
    n = len(names)
    while len(names):
        name = names.pop()  # get last element of a list
        print('name %r : ' % n, name)
        n -= 1  # for clear printout only
        file.write(name)  # write the name in the file
        file.write('\n')  # add line break
    file.close()  # close file stream


names = []
secretname = 'abdoul'
guessfile = 'guessname.txt'

print('Guess 5 names')
while len(names) < 5:
    i = len(names) + 1
    prompt_text = 'name %r : ' % i
    names.append(notEmptyInput(prompt_text))
found = checkNameGuesses(names, secretname)
if found:
    print('Congrats!, you found the secret name \U0001F44C')
else:
    print("Nice try! you lost \U0001f61d")

reverseNamesAndWriteToFile(names, guessfile)

#Basic Module
#A module is simply a file containing functions that we can import into
#other programs.

def formatToDollars(number):
    print("$%4.2f" % (number))


def askQuestion(prompt_text: str,options: set, err: str) -> str:
    input_value = input(prompt_text)
    while input_value.lower() not in options:
        print(err)
        input_value = input(prompt_text)
    return input_value
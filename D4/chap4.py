# docstring
def searchForVowel():
    """ docstring example """
    vowels = set('aeoui')
    sentence = set('this is just random')
    found = sentence.intersection(vowels)
    print('Vowels found in the sentence are: ', found)


def search4letters(phrase: str, letters: str) -> set:
    return set(phrase).intersection(set(letters))

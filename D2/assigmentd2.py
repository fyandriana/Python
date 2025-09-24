# Create a program that takes in a sentence from the user and reverse it using loop

user_sentence = input('Enter your sentence: ') # get user sentence
reversed_sentence = ""
i = len(user_sentence)-1 # init counter at the length of the sentence.

print('Your sentence: ',user_sentence) # Print the original sentence

for ch in user_sentence: # reverses all the characters using a loop.
    reversed_sentence += user_sentence[i]
    i -=1

print('Your reversed sentence: ',reversed_sentence) # Print the reversed sentence.


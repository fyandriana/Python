# Create a function named
# sortName(firstname, lastname, sortorder = "firstlast")
# that has an optional parameter sortorder.
# This will be defaulted at "firstlast"
# but the user can also input "lastfirst".
# If it is left at default,
# print out the name as "First Last".
# If they select "lastfirst" print out the name as "Last, First".
#
# Write a program that will ask
# the user for their first and last name,
# then supply these to the sortName
# function for both default and lastfirst sortorder.

def sortName(firstname, lastname, sortorder="firstlast"):
    if sortorder == 'lastfirst':
        print(lastname+',', firstname)
    else:
        print(firstname, lastname)


firstname = ''
lastname = ''
while not len(firstname):  # not accepting empty value
    firstname = input('Enter your firstname:')
while not len(lastname):  # not accepting empty value
    lastname = input('Enter your your lastname:')

sortorder = 'unknown'
while sortorder not in {'lastfirst', 'firstlast', ''}:
    # keep asking if the user type any sorting value
    print('How do you want to output your name? '
          'Please enter one of the following:')
    print('firstlast: Firstname following lastname, '
          'this option will be taken if empty')
    print('lastfirst: Lastname following firstname')
    sortorder = input()

sortName(firstname, lastname, sortorder)

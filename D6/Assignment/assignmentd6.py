# import sqlite3 library for database
import sqlite3

def askQuestion(prompt_text: str,options: set, err: str) -> str:
    input_value = input(prompt_text)
    while input_value.lower() not in options:
        print(err)
        input_value = input(prompt_text)
    return input_value


def insertRow(db , choice: str):
    db.row_factory = sqlite3.Row
    cursor = db.cursor()
    cursor.execute("INSERT INTO survey VALUES (NULL, '%s');" % choice)  # insert choice into survey table
    cursor.close()


def countChoice(db, choice):
    cursor = db.cursor()
    cursor.execute("SELECT count(*) FROM survey WHERE choice = '%s' " % choice)  # execute our sql statement
    rows = cursor.fetchone()  # store all rows in a variable
    return list(rows)[0]


# open database connexion
db = sqlite3.connect('data/volahantanirina.db')  # connecting to the database file
cursor = db.cursor()

""" uncomment to recreate  table """
# cursor.execute("Drop table if exists survey")
# cursor.execute(" CREATE TABLE survey(id integer primary key, " # creating the table survey(id,choice)
#               "choice TEXT(50))")

# ask user if he would like to submit his favorite color
quit = False
# define favorite colors dictionary
colors = {'1': 'Black', '2': 'White', '3': 'Red', '4': 'Blue', '5': 'Green', '9': 'Quit'}

while True:
    color = askQuestion("Would you want to submit your favorite color? y/n: ", {'y', 'n'},'Invalid Option, Please enter again')
    if color == 'n': # end program if the user doesn't wish to add another color
        print('Thank you, Bye!')
        break

    options = set(colors.keys()) # cast dict_key type to set
    options_text = '\n' # concatenate keys in order to prepare message options
    for key,option in colors.items():
        options_text += key + ' - ' + option + '\n'
    favorite_color = askQuestion("What is your favorite color? %s " % options_text, options, 'Invalid Selection, Please select from the options below')

    if favorite_color == '9': # the user choose to quit, end program
        print('Thank you, Bye!')
        break

    insertRow(db, favorite_color +' - '+ colors.get(favorite_color)) # insert data into the database

db.commit() # commit all submission

# Output the total of users' favorite colors
for key in colors.keys():
    if key == '9': # skip quit option
        continue
    color = colors.get(key)
    nb = countChoice(db,key + ' - '+ color)
    print('Total %s : %r ' % (color,nb))

cursor.close() # close db connection

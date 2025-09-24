from tkinter import *
from tkinter.scrolledtext import ScrolledText
from tkinter import messagebox
from tkinter import filedialog
import os

# init filename will go global
filename = ""

def saveFile():
    global filename
    if filename == "":
        filename = filedialog.asksaveasfile(mode = 'r+', defaultextension = '.txt')
    if filename != None:
      data = inputText.get(1.0, END)
    try:
        filename.write(data)
        name = os.path.basename(filename.name)  # get current file's name
        np.title('Notepad - %s' % name) # update the name of the file shown on window
        filename.close()
    except Exception as ex:
        messagebox.showerror(title="Error", message = ex)


def saveAsFile():
    filename = filedialog.asksaveasfile(mode='w', defaultextension='.txt')
    if filename != None:
        data = inputText.get(1.0, END)
    try:
        filename.write(data)
        name = os.path.basename(filename.name)  # get current file's name
        np.title('Notepad - %s' % name) # update the name of the file shown on window
        filename.close()
    except Exception as ex:
        messagebox.showerror(title="Error", message = ex)

def copySelection():
    np.focus_get().event_generate("<<Copy>>")

def pasteSelection():
    np.focus_get().event_generate("<<Paste>>")


np = Tk()
np.title('Notepad')
# the editor is resizable not fixed size
np.resizable(True,True)
# init and add the text input to the window
inputText = ScrolledText(np)

# add Main menu
npMenu = Menu(np)
np.configure(menu=npMenu)

# adding file menu
fileMenu = Menu(npMenu, tearoff = False)
npMenu.add_cascade(label='File', menu = fileMenu)
fileMenu.add_command(label = 'Save ', command = saveFile)
fileMenu.add_command(label = 'Save As', command = saveAsFile)

# adding edit menu for copy and pase
editMenu = Menu(npMenu, tearoff = False)
npMenu.add_cascade(label='Edit', menu = editMenu)

# adding options in edit menu
editMenu.add_command(label='Copy \t Ctrl+C', command = copySelection)
editMenu.add_command(label='Paste \t Ctrl+V', command = pasteSelection)

# make the editor filling the window, and expandable
inputText.pack(fill="both", expand=True)
np.mainloop()
# Import necessary packages 
from tkinter import *
from tkinter.filedialog import askopenfilename, asksaveasfilename   #opens a file selection dialog to choose a file.,opens a dialog to save a file.

# Setup Root Window
window = Tk()
window.title("Codingal's Text Editor")
window.geometry("600x500")
window.rowconfigure(0, minsize=800, weight=1)
window.columnconfigure(1, minsize=800, weight=1)    #controls the behavior of row 0.
#controls the behavior of column 1.
#allows the row and column to expand when the window size changes.
#sets the minimum size.

# Function to Open a file
def open_file():
	"""Open a file for editing."""
	filepath = askopenfilename(
		filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]   #Opens a file dialog showing, .txt files,All file types
	)
	if not filepath:
		return  #If the user closes the dialog without choosing a file, the function stops.
	txt_edit.delete(1.0, END)   #Deletes all text currently in the editor,1.0 means line 1, character 0 (the beginning of the text widget),END means the end of the text.
	# if a file is opened then display the contents of the file
	with open(filepath, "r") as input_file:
		# Read contents of the input file
		text = input_file.read()	#Opens the selected file in read mode (r),Reads the entire content into the variable text
		# Insert contents of the file in the editor box
		txt_edit.insert(END, text)	#Inserts the file content into the text editor.
		input_file.close()
	window.title(f"Codingal's Text Editor - {filepath}")	#Shows the currently opened file name in the title bar.

# Function to Save a file
def save_file():
	# Save the current file as a new file
	filepath = asksaveasfilename(
		defaultextension="txt",	#automatically adds .txt
		filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")],
	)
	if not filepath:
		return	#Stops the function if the user cancels.
	with open(filepath, "w") as output_file:
		# Read the edited content and update in the output file
		text = txt_edit.get(1.0, END)	#gets all text from the editor.
		output_file.write(text)
	window.title(f"Codingal's Text Editor - {filepath}")

# Add widgets in the application
txt_edit = Text(window)	#Creates the main text editing area
fr_buttons = Frame(window, relief=RAISED, bd=2)#Creates a frame to hold the buttons.border width 2
btn_open = Button(fr_buttons, text="Open", command=open_file)	#When clicked, it runs open_file().
btn_save = Button(fr_buttons, text="Save As...", command=save_file)

btn_open.grid(row=0, column=0, sticky="ew", padx=5, pady=5)	#row and column determine position,sticky="ew" stretches the button horizontally.
btn_save.grid(row=1, column=0, sticky="ew", padx=5)

fr_buttons.grid(row=0, column=0, sticky="ns")	#The button frame is placed on the left.The text editor is placed on the right and expands in all directions.
txt_edit.grid(row=0, column=1, sticky="nsew")

# Start the GUI event loop
window.mainloop()
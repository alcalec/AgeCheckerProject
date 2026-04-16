from tkinter import *
from tkinter import messagebox
from age_checker import check_age

# Check 3: The import allows the GUI program to call the check_age program

def handle_check_age():
    try:
        age = int(age_entry.get())
        result = check_age(age)
        result_label.config(text = result)
    
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter a valid positive age")

root = Tk()
root.title("Age Checker")
root.geometry("300x200")

title_label = Label(root, text = "Age Checker")
title_label.pack(pady = 10)

age_label = Label(root, text = "Enter your age: ")
age_label.pack()

age_entry = Entry(root)
age_entry.pack()

check_button = Button(root, text = "Check Age", command = handle_check_age)
check_button.pack(pady = 10)

result_label = Label(root, text = "")
result_label.pack()

root.mainloop()

# Check 4: root = Tk() creates the window
# root.mainloop() creates the loop that keeps the window open

# Check 5: The label shows the text above and isn't clickable and an entry allows for text
# .pack() creates the parameters for the widgets

# Check 6: age_entry.get() will return the string of the age the user typed
# It needs to be an integer not a string when it goes to check_age()

# Check 7: We don't want the function to run so we don't use ()
# Negative numbers broke the program and the string broke returned an error

# Check 8: It can happen if the input is words or if it is negative numbers
# A messagebox is better because it doesn't crash and they can continue using it
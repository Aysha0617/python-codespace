import tkinter as tk
from tkinter import messagebox

# Function to display selected options
def show_selection():
    # Get selected radio button value
    selected_option = radio_var.get()
    
    # Get the values of selected checkboxes
    selected_checkboxes = []
    if checkbox_var1.get():
        selected_checkboxes.append("Option 1")
    if checkbox_var2.get():
        selected_checkboxes.append("Option 2")
    if checkbox_var3.get():
        selected_checkboxes.append("Option 3")

    # Display the results in a message box
    result_message = f"Selected Radio Option: {selected_option}\n"
    result_message += "Selected Checkboxes: " + ", ".join(selected_checkboxes)
    messagebox.showinfo("Selection", result_message)

# Create the main window
root = tk.Tk()
root.title("Radio Buttons and Checkboxes Example")

# Create a Label widget
label = tk.Label(root, text="Choose an option:")

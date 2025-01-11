import tkinter as tk
from tkinter import ttk

# Function to change the background color
def change_bg_color(event):
    selected_color = color_combobox.get()  # Get the selected color
    root.configure(bg=selected_color)  # Change the background color of the window

# Create the main window
root = tk.Tk()
root.title("Change Background Color")

# Create a label to instruct the user
label = tk.Label(root, text="Select a color to change the background:", font=("Arial", 12))
label.pack(pady=10)

# Create a dropdown menu (combobox) with color options
color_options = ["white", "red", "blue", "gree

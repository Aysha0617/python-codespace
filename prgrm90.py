import tkinter as tk
from tkinter import messagebox

# Function for File -> Open action
def open_file():
    messagebox.showinfo("Open", "Open File clicked")

# Function for File -> Save action
def save_file():
    messagebox.showinfo("Save", "Save File clicked")

# Function for Edit -> Copy action
def copy():
    messagebox.showinfo("Copy", "Copy action clicked")

# Function for Edit -> Cut action
def cut():
    messagebox.showinfo("Cut", "Cut action clicked")

# Function for Help -> About action
def about():
    messagebox.showinfo("About", "This is a basic menu bar example using Tkinter")

# Create the main window
root = tk.Tk()
root.title("GUI with Menu Bar")

# Create the menu bar
menu_bar = tk.Menu(root)

# Create the "File" menu


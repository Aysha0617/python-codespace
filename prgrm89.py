import tkinter as tk
from tkinter import messagebox

# Create the main window
root = tk.Tk()
root.title("Login Form")

# Function to check login credentials
def check_login():
    username = entry_username.get()
    password = entry_password.get()
    
    # Example username and password
    correct_username = "user"
    correct_password = "password"
    
    # Check if the entered credentials are correct
    if username == correct_username and password == correct_password:
        messagebox.showinfo("Login", "Login Successful!")
    else:
        messagebox.showerror("Login", "Invalid username or password")

# Create the labels and entry fields for username and password
label_username = tk.Label(root, text="Username:")
la

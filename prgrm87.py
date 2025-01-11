import tkinter as tk

# Create the main window
root = tk.Tk()
root.title("Hello World App")

# Define the function to display "HELLO WORLD"
def display_hello():
    label.config(text="HELLO WORLD")

# Create a button widget
button = tk.Button(root, text="Click Me", command=display_hello)

# Create a label widget to display the message
label = tk.Label(root, text="")

# Place the button and label in the window
button.pack(pady=10)
label.pack(pady=10)

# Run the main event loop
root.mainloop()

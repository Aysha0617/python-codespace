import tkinter as tk
from tkinter import messagebox

# Function to display the selected item
def show_selection():
    selected_item = listbox.get(tk.ACTIVE)  # Get the currently selected item
    if selected_item:
        messagebox.showinfo("Selection", f"You selected: {selected_item}")
    else:
        messagebox.showwarning("Selection", "Please select an item from the list")

# Create the main window
root = tk.Tk()
root.title("Item Selection from List")

# Create a label to instruct the user
label = tk.Label(root, text="Select an item from the list:", font=("Arial", 12))
label.pack(pady=10)

# Create a list of items to display in the Listbox
items = ["Apple", "Banana", "Cherry", "Date", "Grapes", "Mango", "Orange", "Pineapple"]

# Create a Listbox widget to display the items
listbox = tk.Listbox(root, height=6, selectmode=tk.SINGLE)
for item in items:
    listbox.insert(tk.END, item)  # Insert each item in the Listbox
listbox.pack(pady=10)

# Create a button to show the selected item
button = tk.Button(root, text="Show Selection", command=show_selection)
button.pack(pady=20)

# Run the Tkinter event loop
root.mainloop()

import matplotlib.pyplot as plt

# Sample data
x = [1, 2, 3, 4, 5]
y = [10, 20, 25, 30, 40]

# Creating a line plot
plt.figure(figsize=(8, 6)) # Optional: Sets the figure size
plt.plot(x, y, marker='o', linestyle='-', color='blue', label='Sample Data')

# Adding labels and title
plt.xlabel('X-axis')
plt.ylabel('Y-axis')
plt.title('Simple Line Plot using Matplotlib')
plt.legend()
plt.grid(True) # Optional: Adds a grid for better visualization

# Display the plot
plt.show()

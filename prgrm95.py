import matplotlib.pyplot as plt
import numpy as np

# Generate random data for x and y axes
x = np.random.rand(50)  # 50 random points between 0 and 1 for x
y = np.random.rand(50)  # 50 random points between 0 and 1 for y

# Create a scatter plot
plt.scatter(x, y, color='blue', marker='o')

# Add title and labels
plt.title('Scatter Plot with Random Data Points')
plt.xlabel('X values')
plt.ylabel('Y values')

# Show the plot
plt.show()

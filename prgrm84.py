import numpy as np

# Create a 2D array (3x3 for example)
array_2d = np.array([[1, 2, 3],
                     [4, 5, 6],
                     [7, 8, 9]])

# Calculate the sum of each row (axis=1)
row_sum = np.sum(array_2d, axis=1)

# Calculate the sum of each column (axis=0)
col_sum = np.sum(array_2d, axis=0)

# Print the results
print("2D Array:")
print(array_2d)

print("\nSum of each row:")
print(row_sum)

print("\nSum of each column:")
print(col_sum)

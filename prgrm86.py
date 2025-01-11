import numpy as np

# Define two matrices
matrix1 = np.array([[1, 2],
                    [3, 4]])

matrix2 = np.array([[5, 6],
                    [7, 8]])

# Perform matrix multiplication
result = np.matmul(matrix1, matrix2)

# Alternatively, you can also use the dot function:
# result = np.dot(matrix1, matrix2)

# Print the result
print("Matrix 1:")
print(matrix1)

print("\nMatrix 2:")
print(matrix2)

print("\nMatrix multiplication result:")
print(result)

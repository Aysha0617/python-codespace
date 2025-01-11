import numpy as np

# Coefficient matrix A
A = np.array([[3, 4],
              [2, 5]])

# Right-hand side matrix B
B = np.array([10, 11])

# Use numpy.linalg.solve() to solve for X (x, y)
X = np.linalg.solve(A, B)

# Print the solution
print("Solution for the system of equations:")
print(f"x = {X[0]}")
print(f"y = {X[1]}")

# NumPy program to create a 5x5 matrix
# and calculate row-wise sum, column-wise sum,
# transpose, and determinant

import numpy as np

# Create 5x5 matrix with random integers (1 to 50)
matrix = np.random.randint(1, 51, (5, 5))

# Display matrix
print("Original Matrix:\n")
print(matrix)

# Row-wise sum
row_sum = np.sum(matrix, axis=1)

# Column-wise sum
col_sum = np.sum(matrix, axis=0)

# Transpose of matrix
transpose_matrix = matrix.T

# Determinant of matrix
determinant = np.linalg.det(matrix)

# Display results
print("\nRow-wise Sum:")
print(row_sum)

print("\nColumn-wise Sum:")
print(col_sum)

print("\nTranspose of Matrix:")
print(transpose_matrix)

print("\nDeterminant of Matrix:")
print(determinant)
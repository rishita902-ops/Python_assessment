import numpy as np

# Create two matrices
A = np.array([[1, 2],
              [3, 4]])

B = np.array([[5, 6],
              [7, 8]])

print("Matrix A:")
print(A)

print("\nMatrix B:")
print(B)

# Addition
addition = A + B
print("\nAddition of A and B:")
print(addition)

# Subtraction
subtraction = A - B
print("\nSubtraction of A and B:")
print(subtraction)

# Multiplication
multiplication = np.dot(A, B)
print("\nMultiplication of A and B:")
print(multiplication)

# Inverse of matrices
inverse_A = np.linalg.inv(A)
inverse_B = np.linalg.inv(B)

print("\nInverse of Matrix A:")
print(inverse_A)

print("\nInverse of Matrix B:")
print(inverse_B)
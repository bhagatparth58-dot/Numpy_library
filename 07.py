import numpy as np

# Create matrices
A = np.array([[1, 2, 3],
              [4, 5, 6],
              [7, 8, 9]])

B = np.array([[9, 8, 7],
              [6, 5, 4],
              [3, 2, 1]])

print("Matrix A:")
print(A)

print("\nMatrix B:")
print(B)

# Matrix addition
addition = A + B
print("\nMatrix Addition (A + B):")
print(addition)

# Matrix multiplication
matrix_multiplication = A @ B 
print("\nMatrix Multiplication (A @ B):")
print(matrix_multiplication)     # or np.dot(A, B)

# Element-wise multiplication
elementwise_multiplication = A * B
print("\nElement-wise Multiplication (A * B):")
print(elementwise_multiplication)
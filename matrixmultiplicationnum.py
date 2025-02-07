import numpy as np
A = np.array([[1, 2],
              [3, 4]])

B = np.array([[5, 6],
              [7, 8]])
C = np.dot(A, B)
print("matrix A:")
print(A)
print("\nMatrix B:")
print("\nResult of Matrix Multiplication (A * B):")
print(C)
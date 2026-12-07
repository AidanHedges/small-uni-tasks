import numpy as np

matrix = np.array([
    [2, 4, 6, 8],
    [1, 3, 5, 7],
    [10, 20, 30, 40],
])

print("Second row:", matrix[1, :])
print("Third column:", matrix[:, 2])
print("Submatrix:\n", matrix[:2, 2:])

matrix[:, -1] = 0
print("Matrix with last column set to zero:\n", matrix)

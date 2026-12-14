import numpy as np
from scipy import linalg

A = np.array([[1,2],[3,4]])
B = np.array([[5],[6]])

X = linalg.solve(A, B)
print(X)
print("Checking results, following vector should be all zeros")
print(A.dot (X) - B)
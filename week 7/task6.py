import numpy as np

array = np.zeros((10, 10))

array[3:7, 3:7] = 5
array[0, :] = 1
np.fill_diagonal(array, 9)

print("Middle square, first row, and diagonal modified:\n", array)

cross = np.zeros((10, 10))
cross[5, :] = 1
cross[:, 5] = 1
print("Cross:\n", cross)
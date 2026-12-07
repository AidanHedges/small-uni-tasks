import numpy as np

array_3d = np.arange(3 * 4 * 5).reshape(3, 4, 5)

print("First layer:\n", array_3d[0])
print("Second and fourth columns from every row:\n", array_3d[:, :, [1, 3]])
print("Last 2 layers:\n", array_3d[-2:])
print("Mean of each layer:", array_3d.mean(axis=(1, 2)))

import numpy as np

grid = np.arange(36).reshape(6, 6)

print("Middle 2 rows:\n", grid[2:4, :])
print("Middle 2 columns:\n", grid[:, 2:4])
print("Diagonal elements:", grid[np.arange(6), np.arange(6)])

border = np.zeros(grid.shape, dtype=bool)
border[0, :] = True
border[-1, :] = True
border[:, 0] = True
border[:, -1] = True
print("Border elements:", grid[border])

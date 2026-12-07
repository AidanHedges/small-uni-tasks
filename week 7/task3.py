import numpy as np

rng = np.random.default_rng(42)
values = rng.integers(0, 51, size=20)

print("Generated:", values)
print("Values greater than 30:", values[values > 30])
print("Even values:", values[values % 2 == 0])

values[values < 10] = 10
print("After replacing values below 10:", values)

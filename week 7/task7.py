import numpy as np

readings = np.arange(1, 51).reshape(10, 5)
sensors = [0, 2, 4]
time_steps = slice(2, 7)

print("Readings for sensors 1, 3, and 5 at time steps 3–7:\n",
      readings[time_steps, :][:, sensors])

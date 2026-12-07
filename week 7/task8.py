import numpy as np
import matplotlib.pyplot as plt

x = np.array([-5, 0, 5, 10, 12, 14, 15])
y = np.array([-0.4, 0.0, 0.6, 1.1, 1.45, 1.6, 1.55])

coefficients = np.polyfit(x, y, 2)
a, b, c = coefficients

print("Polynomial coefficients (highest degree first):", coefficients)
print(f"Fitted equation: CL = {a:.6f}alpha^2 + {b:.6f}alpha + {c:.6f}")

lift_at_8 = np.polyval(coefficients, 8)
print("Estimated lift coefficient at alpha = 8 degrees:", lift_at_8)

smooth_x = np.linspace(-5, 15, 100)
smooth_y = np.polyval(coefficients, smooth_x)

plt.scatter(x, y, color="blue", label="Original data")
plt.plot(smooth_x, smooth_y, color="red", label="Fitted quadratic")
plt.xlabel("Angle of attack (degrees)")
plt.ylabel("Lift coefficient")
plt.title("Quadratic Fit for Aerodynamic Test Data")
plt.legend()
plt.grid(True)
plt.savefig("task8_plot.png", dpi=150, bbox_inches="tight")
plt.show()

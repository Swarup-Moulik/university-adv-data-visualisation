import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import gaussian_kde

marks = [45, 55, 60, 65, 68, 70, 72, 75, 85, 95]

# Plot normalized histogram
plt.hist(marks, bins=5, density=True, alpha=0.5, color="skyblue", edgecolor="black", label="Histogram")

# Compute and plot KDE curve
kde = gaussian_kde(marks)
x_vals = np.linspace(min(marks) - 10, max(marks) + 10, 200)
plt.plot(x_vals, kde(x_vals), color="teal", linewidth=2, label="KDE Curve")

plt.title("Histogram and KDE Plot of Student Marks (Matplotlib)")
plt.xlabel("Marks")
plt.ylabel("Density")
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.legend()

plt.show()

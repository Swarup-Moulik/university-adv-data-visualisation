import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import gaussian_kde

marks = [
    45,
    52,
    56,
    60,
    61,
    63,
    65,
    65,
    67,
    68,
    70,
    71,
    72,
    72,
    73,
    74,
    75,
    76,
    78,
    80,
    81,
    82,
    84,
    85,
    86,
    88,
    90,
    92,
    94,
    96,
]

fig, axes = plt.subplots(2, 2, figsize=(12, 9))

axes[0, 0].hist(marks, bins=8, color="cornflowerblue", edgecolor="black")
axes[0, 0].set_title("Marks Distribution (Histogram)")
axes[0, 0].set_xlabel("Marks")
axes[0, 0].set_ylabel("Frequency")

kde = gaussian_kde(marks)
x_val = np.linspace(min(marks), max(marks), 100)
axes[0, 1].plot(x_val, kde(x_val), color="crimson", lw=2)
axes[0, 1].set_title("Marks Density (KDE)")
axes[0, 1].set_xlabel("Marks")
axes[0, 1].set_ylabel("Density")

axes[1, 0].hist(marks, bins=8, color="cornflowerblue", edgecolor="black")
axes[1, 0].plot(x_val, kde(x_val), color="crimson", lw=2)
axes[1, 0].set_title("Marks Distribution with KDE")
axes[1, 0].set_xlabel("Marks")
axes[1, 0].set_ylabel("Frequency")

x = np.linspace(40, 100, 100)
y = np.linspace(40, 100, 100)
X, Y = np.meshgrid(x, y)
Z = np.exp(-(((X - 72) ** 2)/(2 * 15 ** 2) + ((Y - 72) ** 2)/(2 * 15 ** 2)))
contour = axes[1, 1].contourf(X, Y, Z, cmap="viridis")
fig.colorbar(contour, ax=axes[1, 1])
axes[1, 1].set_title("Derived 2D Contour Plot")
axes[1, 1].set_xlabel("X-axis")
axes[1, 1].set_ylabel("Y-axis")

plt.tight_layout()
plt.show()

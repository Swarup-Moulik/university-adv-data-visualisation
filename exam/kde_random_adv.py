import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

data = np.random.normal(70, 12, 100)
ax = sns.kdeplot(data, color="teal", linewidth=2)

# Extract X (random numbers) and Y (density) coordinates from the plotted KDE line
line = ax.lines[0]
x_vals = line.get_xdata()
y_vals = line.get_ydata()

# Print every tenth coordinate rounded to 2 and 6 decimal places
print("Random (X)   | Density (Y)")
print("-" * 26)
for i in range(0, len(x_vals), 10):
    print(f"{x_vals[i]:>9.2f}   | {y_vals[i]:.6f}")

# Add title and axis labels
plt.title("Kernel Density Estimation (KDE) Plot of Random Numbers")
plt.xlabel("Random Numbers")
plt.ylabel("Density")
plt.grid(True, linestyle="--", alpha=0.5)
plt.show()

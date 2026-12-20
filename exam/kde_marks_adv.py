import seaborn as sns
import matplotlib.pyplot as plt

marks = [45, 55, 60, 65, 68, 70, 72, 75, 85, 95]
ax = sns.kdeplot(marks, color="teal", linewidth=2)

# Extract X (marks) and Y (density) coordinates from the plotted KDE line
line = ax.lines[0]
x_vals = line.get_xdata()
y_vals = line.get_ydata()

# Print every tenth coordinate rounded to 2 and 6 decimal places
print("Marks (X)   | Density (Y)")
print("-" * 26)
for i in range(0, len(x_vals), 10):
    print(f"{x_vals[i]:>9.2f}   | {y_vals[i]:.6f}")

# Add title and axis labels
plt.title("Kernel Density Estimation (KDE) Plot of Student Marks")
plt.xlabel("Marks")
plt.ylabel("Density")
plt.grid(True, linestyle="--", alpha=0.5)
plt.show()

import seaborn as sns
import matplotlib.pyplot as plt

marks = [45, 55, 60, 65, 68, 70, 72, 75, 85, 95]

# Both Histogram and KDE
sns.histplot(marks, bins=5, kde=True, stat="density", color="skyblue", edgecolor="black", label="Histogram + KDE")

# Just the KDE
sns.kdeplot(marks, fill=True, color="teal", linewidth=2, label="KDE Curve")

plt.title("Histogram and KDE Plot of Student Marks (Seaborn)")
plt.xlabel("Marks")
plt.ylabel("Density")
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.legend()

plt.show()

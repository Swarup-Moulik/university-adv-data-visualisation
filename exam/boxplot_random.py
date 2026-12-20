import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42) # For reproducable output
data = np.random.normal(loc=50, scale=10, size=100)
'''
plt.boxplot(
    data,
    patch_artist=True,
    boxprops=dict(facecolor='lightblue', edgecolor='black'),
    medianprops=dict(color='red', linewidth=2),
    flierprops=dict(marker="o", markerfacecolor="orange", markeredgecolor="black", markersize=8)
)
'''
plt.boxplot(data, tick_labels=["Normal Data (Mean=50, SD=10)"])
plt.title("Box Plot for Outlier Detection")
plt.xlabel("Dataset")
plt.ylabel("Values")
# plt.xticks([1], ["Normal Data (Mean=50, SD=10)"])
plt.grid(axis="y", linestyle="--", alpha=0.6)
plt.show()

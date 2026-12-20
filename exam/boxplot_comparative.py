import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42) # For reproducable output
data1 = np.random.normal(loc=60, scale=10, size=100)
data2 = np.random.normal(loc=50, scale=10, size=100)
data3 = np.random.normal(loc=40, scale=10, size=100)
datasets = [data1, data2, data3]

plt.boxplot(datasets, tick_labels=['Mean 60', 'Mean 50', 'Mean 40'])
plt.title("Comparative Box Plot")
plt.xlabel("Datasets")
plt.ylabel("Values")
plt.grid(axis="y", linestyle="--", alpha=0.6)
plt.show()

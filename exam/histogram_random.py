import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42) # For reproducable output
data = np.random.normal(loc=50, scale=10, size=100)

counts, bins, patches = plt.hist(data, bins=10, color='skyblue', edgecolor='black')
print("Bin edges :- ", bins)
print("Frequency/Counts :- ", counts)
plt.title("Histogram of 100 Random Values (Mean = 50, SD = 10)")
plt.xlabel("Value Intervals (Bins)")
plt.ylabel("Frequency")
plt.show()

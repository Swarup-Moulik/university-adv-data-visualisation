import numpy as np
import matplotlib.pyplot as plt

marks = [45, 52, 67, 71, 55, 49, 62, 58, 73, 84]

counts, bins, patches = plt.hist(marks, bins=[40, 50, 60, 70, 80, 90], color='blue', edgecolor='black')
plt.yticks([0, 1, 2, 3])
print("Bin edges :- ", bins)
print("Frequency/Counts :- ", counts)
plt.title("Histogram of 10 Student's marks")
plt.xlabel("Value Intervals (Bins)")
plt.ylabel("Frequency")
plt.show()

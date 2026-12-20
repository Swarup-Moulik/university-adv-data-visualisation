import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42) # For reproducable output
data = np.random.normal(loc=50, scale=10, size=100)

q1 = np.percentile(data, 25)
q3 = np.percentile(data, 75)
iqr = q3 - q1
lower_limit = q1 - 1.5 * iqr
upper_limit = q3 + 1.5 * iqr
outliers = data[(data < lower_limit) | (data > upper_limit)]

print(f"Q1 (25th percentile): {q1:.2f}")
print(f"Q3 (75th percentile): {q3:.2f}")
print(f"IQR (Q3 - Q1):        {iqr:.2f}")
print(f"Lower Limit:          {lower_limit:.2f}")
print(f"Upper Limit:          {upper_limit:.2f}")
print("Outliers:", outliers if len(outliers) > 0 else "None")

plt.boxplot(data, tick_labels=["Normal Data (Mean=50, SD=10)"])
plt.title("Box Plot and IQR Outlier Detection")
plt.ylabel("Values")
plt.grid(axis="y", linestyle="--", alpha=0.6)
plt.show()

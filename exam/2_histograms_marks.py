import matplotlib.pyplot as plt

exam_a = [45, 55, 60, 65, 70, 75, 80, 85]
exam_b = [40, 50, 58, 68, 72, 78, 82, 90]

# Plot both histograms with transparency (alpha) and shared bin edges
bins = [40, 50, 60, 70, 80, 90]
plt.hist(exam_a, bins=bins, alpha=0.5, color="blue", edgecolor="black", label="Examination A")
plt.hist(exam_b, bins=bins, alpha=0.5, color="orange", edgecolor="black", label="Examination B")
plt.title("Comparison of Marks Distribution: Examination A vs Examination B")
plt.xlabel("Marks")
plt.ylabel("Number of Students (Frequency)")
plt.legend()
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.show()

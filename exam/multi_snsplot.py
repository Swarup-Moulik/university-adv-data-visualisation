import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

# 1. Create and display the DataFrame
data = {"Student": ["A", "B", "C", "D", "E"], "Marks": [40, 60, 70, 80, 90]}
df = pd.DataFrame(data)
print("Student Marks DataFrame:\n")
print(df)

# 2. Bar Plot
plt.figure()
sns.barplot(data=df, x="Student", y="Marks", color="skyblue", edgecolor="black")
plt.title("Bar Plot of Student Marks")
plt.xlabel("Student")
plt.ylabel("Marks")
plt.show()

# 3. Count Plot
plt.figure()
sns.countplot(data=df, x="Marks", color="lightgreen", edgecolor="black")
plt.title("Count Plot of Student Marks")
plt.xlabel("Marks")
plt.ylabel("Count")
plt.show()

# 4. Scatter Plot
plt.figure()
sns.scatterplot(data=df, x="Student", y="Marks", color="red", s=100)
plt.title("Scatter Plot of Student Marks")
plt.xlabel("Student")
plt.ylabel("Marks")
plt.show()

# 5. Line Plot
plt.figure()
sns.lineplot(data=df, x="Student", y="Marks", marker="o", color="purple", linewidth=2)
plt.title("Line Plot of Student Marks")
plt.xlabel("Student")
plt.ylabel("Marks")
plt.show()

# 6. Histogram
plt.figure()
sns.histplot(data=df, x="Marks", bins=5, color="orange", edgecolor="black")
plt.title("Histogram of Student Marks")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.show()

# 7. Box Plot
plt.figure()
sns.boxplot(data=df, y="Marks", color="teal")
plt.title("Box Plot of Student Marks")
plt.ylabel("Marks")
plt.show()

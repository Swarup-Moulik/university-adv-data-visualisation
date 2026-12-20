import pandas as pd
import matplotlib.pyplot as plt

# Create DataFrame with student marks
data = {
    "Student": ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j"],
    "Marks": [85, 72, 90, 86, 94, 98, 99, 44, 52, 68],
}

df = pd.DataFrame(data)
print("First 5 records :-\n", df.head(5), "\n")
print("Last 5 records :-\n", df.tail(5), "\n")
print("Statistical summary :- \n", df.describe(), "\n")
print("Dataframe info :- ")
df.info()
print()

mean_marks = df['Marks'].mean()
max_marks = df['Marks'].max()
min_marks = df['Marks'].min()
print(f"Mean Marks:    {mean_marks:.2f}")
print(f"Maximum Marks: {max_marks}")
print(f"Minimum Marks: {min_marks}\n")

above_80 = df[df["Marks"]>80]
print("Students Scoring More Than 80 Marks:\n", above_80, "\n")

plt.bar(df["Student"], df["Marks"], color="steelblue", edgecolor="black", label="Marks")
plt.title("Marks Obtained by Students")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.ylim(0, 105)
plt.xticks(rotation=45)  # Rotates X-axis labels
plt.grid(axis="y", linestyle="--", alpha=0.6)
plt.legend()
plt.show()

# Alter Way
'''
df.plot(
    kind="bar",
    x="Student",
    y="Marks",
    color="steelblue",
    edgecolor="black",
    rot=45  # Rotates X-axis labels directly inside df.plot()!
)

plt.title("Marks Obtained by Students")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.ylim(0, 105)
plt.grid(axis="y", linestyle="--", alpha=0.6)
plt.show()
'''

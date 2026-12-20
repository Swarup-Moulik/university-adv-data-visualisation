import pandas as pd
import matplotlib.pyplot as plt

# Create DataFrame with student marks
data = {
    "Student": ["A", "B", "C", "D", "E"],
    "Math": [80, 75, 90, 85, 88],
    "Science": [78, 74, 88, 82, 86],
    "English": [85, 80, 92, 87, 89]
}

df = pd.DataFrame(data)
df.set_index("Student", inplace=True)
df.plot(kind="bar", color=["royalblue", "mediumseagreen", "coral"], edgecolor="Black", rot=0)

plt.title("Student Performance Comparison")
plt.xlabel("Student")
plt.ylabel("Marks")
plt.ylim(0, 100)
plt.legend(title="Subjects")
plt.show()

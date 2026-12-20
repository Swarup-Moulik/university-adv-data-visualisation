import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

data = {
    "Mathematics":[80, 85, 78, 90, 88],
    "Physics":[82, 87, 75, 91, 86],
    "Chemistry": [79, 83, 74, 89, 84]
}
df = pd.DataFrame(data)

corr_matrix = df.corr()
print("Correlation Matrix:\n", corr_matrix)

sns.heatmap(corr_matrix, annot=True, cmap="coolwarm", fmt=".4f", linewidths=0.5)
plt.title("Correlation Matrix Heatmap of Student Marks")
plt.show()

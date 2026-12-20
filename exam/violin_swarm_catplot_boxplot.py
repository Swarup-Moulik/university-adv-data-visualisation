import seaborn as sns
import matplotlib.pyplot as plt


tips = sns.load_dataset("tips")

# Display all records of day, total_bill, and tip columns using to_string()
print("Tips Dataset (day, total_bill, tip):\n")
print(tips[["day", "total_bill", "tip"]].to_string())

# Violin Plot: Distribution of total bills across different days
plt.figure()
sns.violinplot(data=tips, x="day", y="total_bill", palette="pastel", hue="day", legend=False)
plt.title("Violin Plot: Distribution of Total Bills Across Days")
plt.xlabel("Day")
plt.ylabel("Total Bill ($)")
plt.show()

# Swarm Plot: Individual total bill values across different days
plt.figure()
sns.swarmplot(data=tips, x="day", y="total_bill", palette="Set2", hue="day", legend=False)
plt.title("Swarm Plot: Individual Total Bill Values by Day")
plt.xlabel("Day")
plt.ylabel("Total Bill ($)")
plt.show()

# Cat Plot (Bar Plot): Average tips given on different days
sns.catplot(data=tips, x="day", y="tip", kind="bar", palette="muted", hue="day", legend=False)
plt.title("Cat Plot (Bar): Average Tips Given on Different Days")
plt.xlabel("Day")
plt.ylabel("Average Tip ($)")
plt.show()

# Box Plot: Distribution of total bills across different days
plt.figure()
sns.boxplot(data=tips, x="day", y="total_bill", hue="day", palette="pastel", legend=False)
plt.title("Box Plot: Distribution of Total Bills Across Days")
plt.xlabel("Day")
plt.ylabel("Total Bill ($)")
plt.show()

import seaborn as sns
import matplotlib.pyplot as plt

tips = sns.load_dataset("tips")
sns.catplot(data=tips, x="day", y="tip", kind="bar", hue="day", palette="muted", legend=False)
plt.title("Average Tip Received on Different Days")
plt.xlabel("Day")
plt.ylabel("Average Tip ($)")
plt.show()

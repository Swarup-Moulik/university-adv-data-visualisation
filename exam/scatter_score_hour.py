import matplotlib.pyplot as plt

hours = [1, 2, 3, 4, 5, 6, 7]
scores = [40, 50, 58, 65, 75, 85, 95]
plt.scatter(hours, scores, color='green', marker='o', s=80, label='Scores')
plt.title("Practice Hours vs Test Scores")
plt.xlabel("Hours Spent Practicing (per week)")
plt.ylabel("Weekly Coding Test Score")
plt.grid(True, linestyle="--", alpha=0.6)
plt.legend()
plt.show()

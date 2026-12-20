import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
y = [10, 20, 25, 30, 40]

plt.plot(x, y, color="blue", marker="o", linestyle="-", linewidth=2, label="Trend")
# plt.plot(x, y, 'bo-', linewidth=3, label="Trend")
plt.title("Basic Line Plot")
plt.xlabel("X Values")
plt.ylabel("Y Values")
plt.grid(True, linestyle="--", alpha=0.6)
plt.legend()
plt.show()

import matplotlib.pyplot as plt

months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun']
consumption = [120, 135, 110, 150, 170, 160]
plt.plot(months, consumption, color='orange', marker='*', linestyle='--', linewidth=1, label='Bill')
plt.title("Electricity Bill in each month")
plt.xlabel("Months")
plt.ylabel("Electricity label")
plt.legend()
plt.show()

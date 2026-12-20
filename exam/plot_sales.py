import matplotlib.pyplot as plt

saleA = [10,15,20,25,30]
saleB = [8,12,18,22,28]
days = [1,2,3,4,5]
plt.plot(days, saleA, color='red', marker='o', linestyle='-', linewidth=1, label='Product A')
plt.plot(days, saleB, color='green', marker='*', linestyle='--', linewidth=1, label='Product B')
plt.title("Sales in each day")
plt.xlabel("Days")
plt.ylabel("Sales of Product")
plt.legend()
plt.show()

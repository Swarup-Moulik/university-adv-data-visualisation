import matplotlib.pyplot as plt

days = [1, 2, 3, 4, 5, 6, 7]
temperature = [30, 32, 31, 29, 28, 27, 26]

plt.plot(days, temperature, color="orangered", marker="o", linestyle="-", linewidth=2, label="Temperature (°C)")
plt.title("Temperature Variation Over a Week")
plt.xlabel("Days")
plt.ylabel("Temperature (°C)")
plt.xticks(days)  # Ensures all 7 day numbers appear cleanly on the x-axis
plt.grid(True, linestyle="--", alpha=0.6)
plt.legend()
plt.show()

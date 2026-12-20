import numpy as np
import matplotlib.pyplot as plt

x = np.random.randint(0, 100, size=50)
y = np.random.randint(0, 100, size=50)
sizes = np.random.randint(50, 800, size=50)
plt.scatter(x, y, s=sizes, c=sizes, cmap='viridis', edgecolor='black', alpha=0.6, label="Random Numbers")
plt.title("Random 50 numbers bubble chart")
plt.xlabel("Random X numbers")
plt.ylabel("Random Y numbers")
plt.show()

import numpy as np
import matplotlib.pyplot as plt

x = np.random.randint(0, 100, size=50)
y = np.random.randint(0, 100, size=50)
plt.scatter(x, y, marker='o', color='purple', s=60, label="Random Numbers")
plt.title("Random 50 numbers scatter plot")
plt.xlabel("Random X numbers")
plt.ylabel("Random Y numbers")
plt.show()

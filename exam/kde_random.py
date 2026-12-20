import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns

data = np.random.normal(50, 10, 100)
sns.kdeplot(data, fill=True, color='green', linewidth=2, label='KDE Curve')
plt.title("KDE plot on 100 random numbers.")
plt.xlabel('Values')
plt.ylabel('Density')
plt.show()

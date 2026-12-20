import matplotlib.pyplot as plt

activities = ['Sleeping', 'Eating', 'Working', 'Playing']
hours = [7, 2, 10, 5]
colors = ['Blue', 'Brown', 'Orange', 'Green']
plt.pie(hours, labels=activities, colors=colors, autopct='%1.1f%%', startangle=0)
plt.title("Activities in a day")
plt.legend(title='Activities', loc='best')
plt.show()

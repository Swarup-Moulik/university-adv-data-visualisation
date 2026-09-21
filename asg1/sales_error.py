import matplotlib.pyplot as plt

plt.style.use('ggplot')

months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
sales = [120, 135, 98, 150, 170, 160, 180, 175, 190, 210, 205, 225]
error = [8, 10, 7, 12, 9, 11, 10, 8, 13, 12, 10, 15]

plt.figure(figsize=(10, 6))
plt.errorbar(months, sales, yerr=error, fmt='-o', capsize=5, color='teal', label='Monthly Sales ± Error')

plt.title('Monthly Sales Analysis')
plt.xlabel('Month')
plt.ylabel('Sales Units')
plt.xticks(rotation=45)
plt.ylim(80, 250)
plt.legend()
plt.tight_layout()

plt.show()

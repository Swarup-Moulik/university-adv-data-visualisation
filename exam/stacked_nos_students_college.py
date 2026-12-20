import matplotlib.pyplot as plt

male = [30, 25, 20]
female = [20, 25, 30]
departments = ['CSE', 'BCA', 'MCA']
plt.bar(departments, male, color='yellow', label='Males')
plt.bar(departments, female, bottom=male, color='green', label='Females')
plt.ylim(0, 60)
plt.title("Number of Boys and Girls in each class")
plt.xlabel("Departments")
plt.ylabel("No. of Students")
plt.legend()
plt.show()

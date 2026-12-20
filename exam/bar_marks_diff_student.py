import matplotlib.pyplot as plt

marks = [78, 85, 92, 67, 88]
students = ["Andrew", "Myron", "Priya", "Alex", "Brandon"]
plt.bar(students, marks, color="green", label="Marks")
plt.ylim(0, 100)
plt.title("Marks of each Student")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.legend()
plt.show()

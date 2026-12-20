import matplotlib.pyplot as plt

marks = [85, 78, 72, 68, 80]
subjects = ["Computer Science", "Math", "English", "History", "Geography"]
plt.bar(subjects, marks, color="red", label="Marks")
plt.ylim(0, 100)
plt.title("Marks in each Subject")
plt.xlabel("Subjects")
plt.ylabel("Marks")
plt.legend()
plt.show()

import matplotlib.pyplot as plt

boys = [20, 25, 22, 24]
girls = [18, 20, 19, 23]
classes = ["Class1", "Class2", "Class3", "Class4"]
plt.bar(classes, boys, color="blue", label="Boys")
plt.bar(classes, girls, bottom=boys, color="pink", label="Girls")
plt.ylim(0, 50)
plt.title("Number of Boys and Girls in each class")
plt.xlabel("Classes")
plt.ylabel("Number of boys and girls")
plt.legend()
plt.show()

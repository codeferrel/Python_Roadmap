# Scatter plots are used to observe relationships between variables. The scatter() method in the matplotlib library is used to draw a scatter plot.
import matplotlib.pyplot as plt

x = [10, 15, 20, 25, 30]
y = [12, 18, 25, 28, 35]

plt.scatter(x, y)

plt.title("Scatter Plot")
plt.xlabel("Study Hours")
plt.ylabel("Marks")

plt.show()
import matplotlib.pyplot as plt
import numpy as np

categories = ['A', 'B', 'C', 'D']
data = np.array([
    [5, 2, 7, 8],
    [2, 6, 4, 5],
    [3, 2, 1, 9]
])

plt.figure(figsize=(8, 6))
plt.stackplot(categories, data, labels=['Group 1', 'Group 2', 'Group 3'])
plt.title('StackPlot Example')
plt.xlabel('Categories')
plt.ylabel('Values')
plt.legend(loc='upper left')
plt.show()

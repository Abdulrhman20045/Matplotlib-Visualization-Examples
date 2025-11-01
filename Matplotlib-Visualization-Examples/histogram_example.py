import matplotlib.pyplot as plt
import numpy as np

data = np.random.randn(1000)
plt.figure(figsize=(8, 6))
plt.hist(data, bins=30, alpha=0.5, color='blue')
plt.title('Histogram Example')
plt.xlabel('Values')
plt.ylabel('Frequency')
plt.show()

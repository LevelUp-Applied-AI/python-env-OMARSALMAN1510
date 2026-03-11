import sys
import platform
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

print("Python:", sys.version)
print("Platform:", platform.platform())

data = np.random.randn(100)
mean = np.mean(data)
std = np.std(data)

print("Mean:", mean)
print("Std:", std)

plt.hist(data, bins=20)
plt.title("Histogram")
plt.savefig("histogram.png")
print("Saved histogram.png")
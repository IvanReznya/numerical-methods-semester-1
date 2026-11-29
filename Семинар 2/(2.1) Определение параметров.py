import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import lagrange

x = [0, 1, 3]
y = [1, 0.9, 0.5]

poly = lagrange(x, y)
x_graf = np.linspace(0, 3, 100)

res = np.array(poly)
plt.scatter(x, y, color="red")
plt.plot(x_graf, np.polyval(poly, x_graf))
print(f"y0 = {np.e ** res[2]}\ny1 = {res[1]}\ny2 = {res[0]}")
plt.grid()
plt.show()

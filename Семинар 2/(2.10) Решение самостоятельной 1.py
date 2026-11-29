import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import lagrange

x = [1, 1.1, 1.3, 1.4]
x_for_print = np.linspace(1, 1.4, 100)
x_cheb = []


def f(x):
    return np.log(2 * x - 1)


y = [f(x) for x in x]
poly = lagrange(x, y)
print(abs(f(1.2) - poly(1.2)))
error = abs(f(x_for_print) - poly(x_for_print))
# plt.scatter(x, y, color = 'red')
# plt.plot(x_for_print, poly(x_for_print))
# plt.plot(x_for_print, f(x_for_print))
plt.plot(x_for_print, error)
plt.grid()
plt.show()

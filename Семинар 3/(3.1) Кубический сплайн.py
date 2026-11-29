import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import CubicSpline

N = 10


def f(x):
    return 1 / (1 + 25 * x**2)


x = np.linspace(-1, 1, 100)
x_uniform = np.linspace(-1, 1, N + 1)
p_spline = CubicSpline(x_uniform, f(x_uniform))


plt.scatter(x_uniform, f(x_uniform), color="red")
plt.axvline(x=0, color="black")
plt.axhline(y=0, color="black")
plt.plot(x, f(x), linestyle=":")
plt.plot(x, p_spline(x))
plt.grid()
plt.show()

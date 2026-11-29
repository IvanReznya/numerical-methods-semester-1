import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import lagrange

N = 30


def f(x):
    return np.sin(6 * x) + np.sign(np.sin(x + np.exp(2 * x)))


x = np.linspace(-1, 1, 100)

x_uniform = np.linspace(-1, 1, N + 1)
x_cheb = np.array([np.cos(((2 * i + 1) * np.pi) / (2 * (N + 1))) for i in range(N + 1)])

p_uniform = lagrange(x_uniform, f(x_uniform))
p_cheb = lagrange(x_cheb, f(x_cheb))

plt.scatter(x_cheb, f(x_cheb), color="red")
plt.plot(x, f(x))
plt.plot(x, np.polyval(p_uniform, x), linestyle=":", label="равномерное разбиение")
plt.plot(x, np.polyval(p_cheb, x), linestyle=":", label="Чебышевское разбиение")
plt.ylim(-3, 3)
plt.xlim(-1.2, 1.2)
plt.axvline(x=0, color="black")
plt.axhline(y=0, color="black")
plt.grid()
plt.legend()
plt.show()

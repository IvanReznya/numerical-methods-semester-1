import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import lagrange

n = 3


def f(x):
    return np.sin(3 * x + 1)


x_plot = np.linspace(0, np.pi, 100)
x_uniform = np.linspace(0, np.pi, n + 1)
x_cheb = np.array(
    [
        np.pi * 0.5 + np.pi * 0.5 * np.cos(((2 * i + 1) * np.pi) / (2 * (n + 1)))
        for i in range(n + 1)
    ]
)

poly_cheb = lagrange(x_cheb, f(x_cheb))
poly_uniform = lagrange(x_uniform, f(x_uniform))


plt.plot(x_plot, poly_cheb(x_plot), color="red", label="Чебышев")
plt.plot(x_plot, f(x_plot), label="Функция")
plt.plot(x_plot, poly_uniform(x_plot), label="Равномерное разбиение")

plt.grid()
plt.scatter(x_cheb, f(x_cheb))
plt.scatter(x_uniform, f(x_uniform))
plt.axvline(x=0, color="black")
plt.axhline(y=0, color="black")
plt.legend()
plt.show()

import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import lagrange


def f(x):
    return np.sin(2 * x - 1)


n = 6
a = -np.pi * 0.5
b = np.pi * 0.5

x_uniform = np.linspace(-np.pi / 2, np.pi / 2, n)
x_cheb = np.array(
    [
        (a + b) * 0.5 + (b - a) * 0.5 * np.cos(((2 * i + 1) * np.pi) / (2 * (n)))
        for i in range(n)
    ]
)


p_uniform = lagrange(x_uniform, f(x_uniform))
p_cheb = lagrange(x_cheb, f(x_cheb))


x_plot = np.linspace(-np.pi / 2, np.pi / 2, 100)

plt.plot(x_plot, p_uniform(x_plot), label="Равномерное разбиение", ls="--")
plt.plot(x_plot, p_cheb(x_plot), label="Чебышевское разбиение", ls="--")
plt.scatter(x_uniform, f(x_uniform), color="red")
plt.scatter(x_cheb, f(x_cheb), color="blue")
plt.plot(x_plot, f(x_plot))

plt.legend()
plt.grid()
plt.show()

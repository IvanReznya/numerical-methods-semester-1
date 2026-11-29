import matplotlib.pyplot as plt
import numpy as np
from numpy.polynomial.legendre import leggauss

N = 50


def c(x):
    return np.cos(1 / 2 * np.pi * x**2)


def s(x):
    return np.sin(1 / 2 * np.pi * x**2)


def frenels(f, a, b, N):
    nodes, w = leggauss(N)
    nodes_correct = [
        (a + b) * 0.5 + (b - a) * 0.5 * nodes[i] for i in range(len(nodes))
    ]
    res = 0
    for i in range(N):
        res += f(nodes_correct[i]) * w[i]
    return (b - a) * 0.5 * res


x_plot = np.linspace(-5, 5, 1000)
I = [
    1 / 8 * ((2 * frenels(c, 0, x, N) + 1) ** 2 + (2 * frenels(s, 0, x, N) + 1) ** 2)
    for x in x_plot
]


plt.plot(x_plot, I)
plt.axvline(x=0, color="black")
plt.axhline(y=0, color="black")
plt.grid()
plt.show()

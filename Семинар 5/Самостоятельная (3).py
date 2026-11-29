import matplotlib.pyplot as plt
import numpy as np
from numpy.polynomial.legendre import leggauss

N = 48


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


w_plot = np.linspace(0, 5, 1000)
C = [frenels(c, 0, w, N) for w in w_plot]
S = [frenels(s, 0, w, N) for w in w_plot]

plt.plot(C, S)

plt.axvline(x=0, color="black")
plt.axhline(y=0, color="black")
plt.axis("equal")
plt.grid()
plt.show()

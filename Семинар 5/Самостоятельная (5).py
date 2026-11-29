import matplotlib.pyplot as plt
import numpy as np
from numpy.polynomial.legendre import leggauss

O = 428
N = 40


def C(T, x):
    return 9 * (T / O) ** 3 * (x**4 * np.exp(x)) / ((np.exp(x) - 1) ** 2)


def Gauss_l(f, a, b, T, N):
    nodes, weight = leggauss(N)
    nodes_correct = [
        (a + b) * 0.5 + (b - a) * 0.5 * nodes[i] for i in range(len(nodes))
    ]
    res = 0
    for i in range(N):
        res += f(T, nodes_correct[i]) * weight[i]

    return (b - a) * 0.5 * res


Temp = np.linspace(5, 500, 1000)
Cv = [Gauss_l(C, 0, O / t, t, N) for t in Temp]

plt.plot(Temp, Cv)
plt.grid()
plt.show()

import matplotlib.pyplot as plt
import numpy as np
from numpy.polynomial.legendre import leggauss

N = 50


def T(theta, theta0):
    return 2 * np.sqrt(2) / np.sqrt(np.cos(theta) - np.cos(theta0))


def Gauss_l(f, a, b, N):
    nodes, weight = leggauss(N)
    nodes_correct = [
        (a + b) * 0.5 + (b - a) * 0.5 * nodes[i] for i in range(len(nodes))
    ]
    res = 0
    for i in range(N):
        res += f(nodes_correct[i], b) * weight[i]

    return (b - a) * 0.5 * res


max_theta = np.linspace(0, np.pi, 1000)
Period = [Gauss_l(T, 0, theta, N) for theta in max_theta]
Period_lin = [2 * np.pi for _ in range(len(max_theta))]
plt.plot(max_theta, Period)
plt.plot(max_theta, Period_lin)
plt.grid()
plt.show()

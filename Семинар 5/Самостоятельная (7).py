import matplotlib.pyplot as plt
import numpy as np
from numpy.polynomial.legendre import leggauss

N = 30


def T(theta, theta0):
    return 4 / np.sqrt(1 - np.sin(theta0 / 2) ** 2 * np.sin(theta) ** 2)


def Gauss_l(f, a, b, theta0, N):
    nodes, weight = leggauss(N)
    nodes_correct = [
        (a + b) * 0.5 + (b - a) * 0.5 * nodes[i] for i in range(len(nodes))
    ]
    res = 0
    for i in range(N):
        res += f(nodes_correct[i], theta0) * weight[i]

    return (b - a) * 0.5 * res


max_theta = np.linspace(0, np.pi, 1000)
Period = [Gauss_l(T, 0, np.pi / 2, theta, N) for theta in max_theta]
Period_lin = [2 * np.pi for _ in range(len(max_theta))]
plt.plot(max_theta, Period)
plt.plot(max_theta, Period_lin)
plt.grid()
plt.show()

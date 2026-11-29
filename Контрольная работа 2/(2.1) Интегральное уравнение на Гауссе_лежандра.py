import matplotlib.pyplot as plt
import numpy as np
from numpy.polynomial.legendre import leggauss

a = -3
b = 0
N = 20


def K(t, s):
    return t * s


def f(t):
    return 1 - 48 * t - 2 * t**2


def analytic(t):
    return 1 + 1.5 * t - 2 * t**2


def Integration_equation(K, f, a, b, N):
    nodes, weight = leggauss(N)
    nodes_correct = [
        (a + b) * 0.5 + (b - a) * 0.5 * nodes[i] for i in range(len(nodes))
    ]
    weight_correct = [(b - a) * 0.5 * weight[i] for i in range(len(weight))]

    K_mat = np.zeros((N, N))
    F_mat = np.zeros(N)
    E = np.identity(N)

    for i in range(N):
        for j in range(N):
            K_mat[i, j] = weight_correct[j] * K(nodes_correct[i], nodes_correct[j])

    for i in range(N):
        F_mat[i] = f(nodes_correct[i])

    x = np.linalg.solve(E - K_mat, F_mat)

    t_plot = np.linspace(a, b, 100)
    x_num = []

    for t in t_plot:
        res = 0
        for j in range(N):
            res += weight_correct[j] * K(t, nodes_correct[j]) * x[j]
        res += f(t)
        x_num.append(res)

    return t_plot, x_num


t_plot = np.linspace(a, b, 100)
t, x = Integration_equation(K, f, a, b, N)
plt.plot(t, x, lw=3, linestyle="--")
plt.plot(t_plot, analytic(t_plot))
plt.grid()
plt.show()

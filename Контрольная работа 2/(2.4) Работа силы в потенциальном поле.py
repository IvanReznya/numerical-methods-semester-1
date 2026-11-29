import numpy as np
from numpy.polynomial.legendre import leggauss

a = 0
b = 1
N = 5


def F(t):
    F1 = ((1 - np.cos(np.pi * t)) ** 3) / 8
    F2 = (1 - np.sin(np.pi * t) / 2) ** 2
    F3 = 3 * (1 - np.sin(np.pi * t) / 2) * ((1 - np.cos(np.pi * t)) / 2) ** 2

    dx_dt = -np.pi * np.cos(np.pi * t) / 2
    dy_dt = 0
    dz_dt = np.pi * np.sin(np.pi * t) / 2

    return F1 * dx_dt + F2 * dy_dt + F3 * dz_dt


def trap(f, a, b, N):
    h = (b - a) / N
    x = np.linspace(a, b, N + 1)
    res = f(a) + f(b)
    for i in range(1, N):
        res += 2 * f(x[i])
    return h / 2 * res


def Gauss_L(f, a, b, N):
    nodes, weight = leggauss(N)
    nodes_correct = [
        (a + b) * 0.5 + (b - a) * 0.5 * nodes[i] for i in range(len(nodes))
    ]
    res = 0
    for i in range(N):
        res += f(nodes_correct[i]) * weight[i]
    return (b - a) * 0.5 * res


print(trap(F, a, b, N))
print(Gauss_L(F, a, b, N))

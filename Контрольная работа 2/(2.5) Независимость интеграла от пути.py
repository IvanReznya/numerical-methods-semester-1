import numpy as np

a = 0
b = 1
N = 6


def F_1(t):
    return np.exp(t**2) * 1 / 2 * t * np.sin(np.pi - np.pi / 2 * t)


def F_2(t):
    return np.exp(t**2) * 2 * t * np.sin(np.pi - np.pi / 2 * t)


def F_3(t):
    return np.exp(t**2) * np.cos(np.pi - np.pi / 2 * t)


def f(t):
    return F_1(t) * 2 + F_2(t) * 1 / 2 + F_3(t) * (-np.pi / 2)


def Simpson(f, a, b, N):
    h = (b - a) / N
    x = np.linspace(a, b, N + 1)
    weight = np.ones(N + 1)
    weight[1:-1:2] = 4
    weight[2:-1:2] = 2
    return h / 3 * np.sum(f(x) * weight)


print(Simpson(f, a, b, N))

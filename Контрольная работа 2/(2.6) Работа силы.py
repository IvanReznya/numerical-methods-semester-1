import numpy as np

a = 0
b = 1
N = 6


def f(t):
    return 2 * t * np.exp(2 * t**2)


def Simpson(f, a, b, N):
    h = (b - a) / N
    x = np.linspace(a, b, N + 1)
    weight = np.ones(N + 1)
    weight[1:-1:2] = 4
    weight[2:-1:2] = 2
    return h / 3 * np.sum(weight * f(x))


print(Simpson(f, a, b, N))

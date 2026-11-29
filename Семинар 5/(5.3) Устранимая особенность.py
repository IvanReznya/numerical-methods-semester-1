import numpy as np
from numpy.polynomial.legendre import leggauss


def f(x):
    return np.exp(-1 / x**2)


def g(x):
    return np.sin(x) / x


def h(x):
    return x**2 * np.log(x)


def Gauss_legandre(f, a, b, N):
    nodes, weight = leggauss(N)
    nodes_correct = [
        (a + b) * 0.5 + (b - a) * 0.5 * nodes[i] for i in range(len(nodes))
    ]
    res = 0
    for i in range(N):
        res += f(nodes_correct[i]) * weight[i]

    return (b - a) * 0.5 * res


def Simpson(f, a, b, N):
    h = (b - a) / N
    x = np.linspace(a, b, N + 1)
    y1 = f(x)
    y2 = np.zeros(len(x))
    y2[1:-1] = f(x[1:-1])
    y3 = np.zeros(len(x))
    y3[1:-1:2] = 2 * f(x[1:-1:2])
    return h / 3 * np.sum(y1 + y2 + y3)


print("Функция f(x) = e^(-1/x^2)", Gauss_legandre(f, 0, 1, 10))
print("Функция f(x) = sin(x)/x", Gauss_legandre(g, 0, 1, 10))
print("Функция f(x) = x^2 ln(x)", Gauss_legandre(h, 0, 1, 10))

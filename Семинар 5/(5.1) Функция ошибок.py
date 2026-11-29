import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import erf

a = 0
b = 1
N = 5


def f(x):
    return 2 / np.sqrt(np.pi) * np.exp(-(x**2))


def Gauss_Lagrange(f, a, b, N):
    nodes, w = leggauss(N)
    nodes_correct = [
        (a + b) * 0.5 + (b - a) * 0.5 * nodes[i] for i in range(len(nodes))
    ]
    res = 0
    for i in range(N):
        res += f(nodes_correct[i]) * w[i]
    return (b - a) * 0.5 * res


def Simpson(f, a, b, N):
    h = (b - a) / N
    x = np.linspace(a, b, N + 1)
    y1 = f(x)
    y2 = np.zeros(len(x))
    y2[1:-1] = f(x[1:-1])
    y3 = np.zeros(len(x))
    y3[1:-1:2] = 2 * f(x[1:-1:2])
    S = np.sum(y1 + y2 + y3) * h / 3
    return S


print("Симпсон: ", Simpson(f, a, b, N))
print("Гаусс-Лагранж: ", Gauss_Lagrange(f, a, b, N))
print("Встроенная функция: ", erf(1))

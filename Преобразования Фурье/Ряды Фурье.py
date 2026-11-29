import matplotlib.pyplot as plt
import numpy as np
from numpy.polynomial.legendre import leggauss

a = -np.pi
b = np.pi
N = 100


def f(x):
    return np.sin(x) + x


def h(x, n):
    return f(x) * np.cos(np.pi * n * x / a)


def g(x, n):
    return f(x) * np.sin(np.pi * n * x / a)


def Gauss_L(f, a, b, N):
    nodes, weight = leggauss(N)
    nodes_correct = (a + b) / 2 + (b - a) / 2 * nodes
    res = 0
    for i in range(N):
        res += f(nodes_correct[i]) * weight[i]
    return (b - a) / 2 * res


def a_0(f, a, b, N):
    return Gauss_L(f, a, b, N) / b


def a_n(n, a, b, N):
    def integrand(x):
        return f(x) * np.cos(np.pi * n * x / a)

    return Gauss_L(integrand, a, b, N) / b


def b_n(n, a, b, N):
    def integrand(x):
        return f(x) * np.sin(np.pi * n * x / a)

    return Gauss_L(integrand, a, b, N) / b


def Furie(x, a, b, N_terms):
    res = a_0(f, a, b, N) / 2
    for n in range(1, N_terms):
        res += a_n(n, a, b, N) * np.cos(np.pi * n * x / a) + b_n(n, a, b, N) * np.sin(
            np.pi * n * x / a
        )
    return res


x_plot = np.linspace(3 * a, 3 * b, 100)
furie = []
for x in x_plot:
    furie.append(Furie(x, a, b, 40))  # 20 terms in Fourier series

plt.figure(figsize=(10, 6))
plt.plot(x_plot, furie, label="Fourier Series")
plt.plot(x_plot, f(x_plot), "--", label="Original function", lw=3)
plt.legend()
plt.grid(True)
plt.show()

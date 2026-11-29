import matplotlib.pyplot as plt
import numpy as np

a = -10
b = 0
eps = 10**-3


def f(x):
    return np.cos(5 * x) / (1 + x**2)


def Simpson(f, a, b, N):
    x = np.linspace(a, b, N + 1)
    h = (b - a) / N
    y1 = f(x)
    y2 = np.zeros(len(x))
    y2[1:-1] = f(x[1:-1])
    y3 = np.zeros(len(x))
    y3[1:-1:2] = 2 * f(x[1:-1:2])
    S = np.sum(y1 + y2 + y3) * h / 3
    return S


def Adaptive_Simpson(f, a, b, N, eps):
    S0 = Simpson(f, a, b, N)
    S1 = Simpson(f, a, b, 2 * N)
    if abs((S0 - S1) * 16 / 15) < eps / N:
        return S1 + (S0 - S1) * 16 / 15, [a, b]

    c = (a + b) / 2
    s1, x1 = Adaptive_Simpson(f, a, c, N, eps / 2)
    s2, x2 = Adaptive_Simpson(f, c, b, N, eps / 2)
    return s1 + s2, x1 + x2


x_plot = np.linspace(a, b, 1000)
integral, point = Adaptive_Simpson(f, a, b, 4, eps)
plt.scatter(point, f(np.array(point)), color="red")
plt.scatter(point, [0] * len(point), color="green")
plt.plot(x_plot, f(x_plot), label=f"{integral}")
plt.axhline(y=0, color="black")
plt.axvline(x=0, color="black")
plt.legend()
plt.grid()
plt.show()

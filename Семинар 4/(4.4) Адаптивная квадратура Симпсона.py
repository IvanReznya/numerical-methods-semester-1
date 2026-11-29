import matplotlib.pyplot as plt
import numpy as np


def f(x):
    return np.sin(1 / x)


def Simpson(f, a, b, N):  # N - Число отрезков разбиения
    arr = np.linspace(a, b, N + 1)
    h = (b - a) / N
    y1 = f(arr)
    y2 = np.zeros(len(arr))
    y2[1:-1] = f(arr[1:-1])
    y3 = np.zeros(len(arr))
    y3[1:-1:2] = 2 * f(arr[1:-1:2])
    S = np.sum(y1 + y2 + y3) * h / 3
    return S


def Adaptive(f, a, b, eps):
    S0 = Simpson(f, a, b, 2)
    S1 = Simpson(f, a, b, 4)
    if abs(S0 - S1) / 15 < eps:
        return S1, [a, b]

    c = (a + b) / 2
    s1, arr1 = Adaptive(f, a, c, eps / 2)
    s2, arr2 = Adaptive(f, c, b, eps / 2)

    return s1 + s2, arr1 + arr2[1:]


x_plot = np.linspace(0.1, 2, 1000)
integral, point = Adaptive(f, 0.1, 2, 10**-6)
plt.scatter(point, f(np.array(point)), color="red")
plt.scatter(point, [0] * len(point), color="green")
plt.plot(x_plot, f(x_plot), label=f"{integral}")
plt.axhline(y=0, color="black")
plt.axvline(x=0, color="black")
plt.legend()
plt.grid()
plt.show()

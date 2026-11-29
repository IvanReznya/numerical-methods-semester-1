import matplotlib.pyplot as plt
import numpy as np


def p(x):
    return x + 1


def q(x):
    return -2 * np.ones_like(x)


def r(x):
    return (1 - x**2) * np.exp(-x)


def method_diff(p, q, r, x0, xend, A, B, N):
    h = (xend - x0) / N
    x = np.linspace(x0, xend, N + 1)
    x_inner = x[1:-1]
    n = len(x_inner)

    D2 = (
        np.diag([-2.0] * n)
        + np.diag([1.0] * (n - 1), k=1)
        + np.diag([1.0] * (n - 1), k=-1)
    )
    D2 = D2 / h**2

    D1 = (
        np.diag([0.0] * n)
        + np.diag([1.0] * (n - 1), k=1)
        + np.diag([-1.0] * (n - 1), k=-1)
    )
    D1 = D1 / (2 * h)

    P = np.diag(p(x_inner))
    Q = np.diag(q(x_inner))
    r_vec = r(x_inner)

    L = D2 + P @ D1 + Q

    r_vec[0] -= A * (1 / h**2 - p(x_inner[0]) / (2 * h))
    r_vec[-1] -= B * (1 / h**2 + p(x_inner[-1]) / (2 * h))
    y_inner = np.linalg.solve(L, r_vec)
    y = np.concatenate(([A], y_inner, [B]))

    return x, y


A = -1
B = 0.5
N = 100
x0 = 0
xend = 1

x, y = method_diff(p, q, r, x0, xend, A, B, N)

plt.plot(x, y, label="Метод конечных разностей")
plt.legend()
plt.grid()


plt.show()

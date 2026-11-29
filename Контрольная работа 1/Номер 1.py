import matplotlib.pyplot as plt
import numpy as np

x_nodes = [1, 2, 6]
y_nodes = [1, 2, -1]


def f(x):
    return -7 / 20 * x**2 + 41 / 20 * x - 7 / 10


def df(x):
    return -14 / 20 * x + 41 / 20


def Lagrange(x_nodes, y_nodes, x):
    N = len(x_nodes) - 1
    res = 0
    for i in range(N + 1):
        L = 1
        for j in range(N + 1):
            if i != j:
                L *= (x - x_nodes[j]) / (x_nodes[i] - x_nodes[j])
        res += y_nodes[i] * L

    return res


def Bisection(f, a, b, N_max):
    x = np.zeros(3)
    x[0] = a
    x[1] = b
    n = 1
    count = 0
    while abs(x[n] - x[n - 1]) > 1e-12 and count < N_max:
        x[n + 1] = (x[n - 1] + x[n]) / 2
        if f(x[n - 1]) * f(x[n + 1]) > 0:
            x[n - 1] = x[n + 1]
        else:
            x[n] = x[n + 1]
        count += 1
    return x[1]


def Secant(f, a, b, N_max):
    x = np.zeros(N_max + 1)
    x[0] = a
    x[1] = b
    n = 1
    while n < N_max:
        if abs(f(x[n]) - f(x[n - 1])) < 1e-16:
            return x[n]
        x[n + 1] = x[n - 1] - f(x[n - 1]) * (x[n] - x[n - 1]) / (f(x[n]) - f(x[n - 1]))
        n += 1

    return x[n]


def Newton(f, df, x_0, N_max):
    x = np.zeros(N_max + 1)
    x[0] = x_0
    n = 1
    while n <= N_max:
        if abs(df(x[n - 1])) < 1e-16:
            return x[n - 1]
        x[n] = x[n - 1] - f(x[n - 1]) / df(x[n - 1])
        n += 1
    return x[n - 1]


x_plot = np.linspace(min(x_nodes), max(x_nodes), 100)
poly = [Lagrange(x_nodes, y_nodes, x) for x in x_plot]

plt.scatter(x_nodes, y_nodes, color="red")
plt.plot(x_plot, poly)

point_1 = Bisection(f, 4, 6, 20)
point_2 = Secant(f, 4, 6, 20)
point_3 = Newton(f, df, 7, 8)


plt.scatter(x_nodes, y_nodes, color="red")

plt.scatter(
    point_1, f(point_1), color="green", label=f"Корень метода биссекции = {point_1}"
)
plt.scatter(
    point_2, f(point_2), color="green", label=f"Корень метода секущих = {point_2}"
)
plt.scatter(
    point_3, f(point_3), color="red", label=f"Корень метода Ньютона = {point_3}"
)


plt.plot(x_plot, poly)
plt.plot(x_plot, f(x_plot), linestyle="--")
plt.axvline(x=0, color="black")
plt.axhline(y=0, color="black")
plt.legend()
plt.grid()
plt.show()

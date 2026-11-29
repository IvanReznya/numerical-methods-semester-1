import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import solve_ivp

b = 0.5
k = 0.9
m = 1.8
x0 = 1
v0 = 3

y0 = [x0, v0]
t0 = [0, 10]


def f(t, y):
    x, v = y
    return np.array([v, -k / m * x - b / m * v])


def x_t(t):
    w = np.sqrt(k / m - (b / (2 * m)) ** 2)
    return np.exp(-b * t / (2 * m)) * (
        x0 * np.cos(w * t) + (v0 + b * x0 / (2 * m)) / w * np.sin(w * t)
    )


def y_t(t):
    w = np.sqrt(k / m - (b / (2 * m)) ** 2)
    return np.exp(-b * t / (2 * m)) * (
        v0 * np.cos(w * t)
        - (b / (2 * m) * (v0 + b * x0 / (2 * m)) / w + w * x0) * np.sin(w * t)
    )


t = np.linspace(0, 10, 1000)
solve = solve_ivp(f, [0, 10], y0, t_eval=t)
t = solve.t
x = solve.y[0, :]
v = solve.y[1, :]

plt.plot(x, v)
plt.plot(x_t(t), y_t(t), ls="--")
plt.xlabel("x")
plt.ylabel("v")
plt.show()

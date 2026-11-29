import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import solve_ivp


def f(t, y):
    return t**2 - y


def More_steps(h, t0, tn, y0):
    t = np.arange(t0, tn + h, h)
    y = np.zeros(len(t))
    y[0] = y0
    for i in range(len(t) - 1):
        y[i + 1] = 1 / (1 + h / 2) * (y[i] + h / 2 * (t[i + 1] ** 2 + t[i] ** 2 - y[i]))
    return t, y


t0 = 0
tn = 5
y0 = 1
h = 0.001

t_my, y_my = More_steps(h, t0, tn, y0)
solve = solve_ivp(f, [t0, tn], [y0], max_step=h)

plt.plot(t_my, y_my)
plt.plot(solve.t, solve.y[0, :], ls="--")

plt.grid()
plt.show()

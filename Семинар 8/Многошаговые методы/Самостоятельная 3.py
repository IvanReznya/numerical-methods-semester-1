import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import solve_ivp


def f(t, y):
    return t**2 - y


def More_steps(f, t0, tend, y0, h):
    t = np.arange(t0, tend + h, h)
    y = np.zeros([len(t), len(y0)])
    y[0] = y0
    for i in range(1, len(t)):
        y[i] = (
            1
            / (1 + h / 2)
            * (y[i - 1] + 1 / 2 * h * (t[i] ** 2 + f(t[i - 1], y[i - 1])))
        )
    return t, y


t0 = 0
tend = 5
y0 = [1]
h = 0.01

time, y = More_steps(f, t0, tend, y0, h)
solve = solve_ivp(f, [t0, tend], y0, max_step=h)

plt.plot(time, y[:, 0])
plt.plot(solve.t, solve.y[0, :], ls="--")
plt.grid()
plt.show()

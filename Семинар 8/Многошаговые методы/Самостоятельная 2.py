import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import solve_ivp


def f(t, y):
    return np.cos(2 * t) - y


def Eyler(f, t, y, h):
    return y + h * f(t, y)


def More_steps(f, t0, tend, y0, h):
    t = np.arange(t0, tend + h, h)
    y = np.zeros([len(t), len(y0)])
    y[0] = y0
    y[1] = Eyler(f, t[0], y[0], h)
    for i in range(2, len(t)):
        y[i] = (
            1
            / (1 + 2 / 3 * h)
            * (4 / 3 * y[i - 1] - 1 / 3 * y[i - 2] + 2 / 3 * h * np.cos(2 * t[i]))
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

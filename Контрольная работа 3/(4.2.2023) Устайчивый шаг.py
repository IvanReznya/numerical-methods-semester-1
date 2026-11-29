import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import solve_ivp


def f(t, u):
    x, y = u
    return np.array([t * np.sin(t) - 5 * x + 12 * y, 2 * x - 7 * y])


def Eyler(f, t0, tend, y0, h):
    t = np.arange(t0, tend + h, h)
    y = np.zeros([len(t), len(y0)])
    y[0] = y0
    for i in range(1, len(t)):
        y[i] = y[i - 1] + h * f(t[i - 1], y[i - 1])

    return t, y


t0 = 0
tend = 3
y0 = [1, -2]
hmax = 2 / 11

time, y = Eyler(f, t0, tend, y0, hmax / 4)
solve = solve_ivp(f, [t0, tend], y0, max_step=hmax)

x, y = y[:, 0], y[:, 1]

plt.plot(time, y)
plt.plot(solve.t, solve.y[1, :], ls="--")
plt.grid()
plt.show()

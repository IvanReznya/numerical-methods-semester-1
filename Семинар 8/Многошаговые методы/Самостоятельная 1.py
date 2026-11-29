import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import solve_ivp


def f(t, y):
    return np.sin(t) - y


def Eyler(f, t, y):
    return y + h * f(t, y)


def More_steps(f, t0, tend, y0, h):
    t = np.arange(t0, tend + h, h)
    y = np.zeros([len(t), len(y0)])
    y[0] = y0
    y[1] = Eyler(f, t[0], y[0])
    for i in range(2, len(t)):
        y[i] = y[i - 1] + h * (
            3 / 2 * f(t[i - 1], y[i - 1]) - 1 / 2 * f(t[i - 2], y[i - 2])
        )
    return t, y


t0 = 0
tend = 5
y0 = [1]
h = 0.01

solve = solve_ivp(f, [t0, tend], y0, max_step=h)
time, y = More_steps(f, t0, tend, y0, h)
plt.plot(
    time,
    y[:, 0],
    label="$y_{k+1} = y_{k} + h(3/2f(t_{k}, y_{k}) - 1/2f(t_{k-1}, y_{k-1}))$",
)
plt.plot(solve.t, solve.y[0, :], ls="--", label="solve_ivp")
plt.legend()
plt.grid()
plt.show()

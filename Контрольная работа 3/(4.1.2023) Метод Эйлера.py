import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import solve_ivp


def f(t, y):
    return (y**2 + y) / t


def Eyler(f, t0, tend, y0, h):
    t = np.arange(t0, tend + h, h)
    y = np.zeros([len(t), len(y0)])
    y[0] = y0
    for i in range(1, len(t)):
        y[i] = y[i - 1] + h * f(t[i - 1], y[i - 1])

    return t, y


t0 = 1
tend = 2
y0 = [-2]
h = 0.005

time1, y1 = Eyler(f, t0, tend, y0, h)
time2, y2 = Eyler(f, t0, tend, y0, h / 3)

solve = solve_ivp(f, [t0, tend], y0, max_step=h)


plt.plot(time1, y1[:, 0], label=f"Eyler h = {h}")
plt.plot(time2, y2[:, 0], label=f"Eyler h = {h / 3}")
plt.plot(solve.t, solve.y[0, :], label="solve_ivp", ls="--")
plt.legend()
plt.grid()
plt.show()

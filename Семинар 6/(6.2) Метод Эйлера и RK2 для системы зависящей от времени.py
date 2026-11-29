import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import solve_ivp


def f(t, u):
    return np.array([3 * u[0], 2 * u[0] + u[1]])


def Eyler(f, t0, t_end, h, y0):
    t = np.arange(t0, t_end + h, h)
    y = np.zeros([len(t), len(y0)])
    y[0] = y0
    for i in range(1, len(t)):
        y[i] = y[i - 1] + h * f(t[i - 1], y[i - 1])
    return t, y


def RK2(f, t0, t_end, h, y0):
    t = np.arange(t0, t_end + h, h)
    y = np.zeros([len(t), len(y0)])
    y[0] = y0
    for i in range(1, len(t)):
        k1 = h * f(t[i - 1], y[i - 1])
        k2 = h * f(t[i - 1] + h / 2, y[i - 1] + k1 / 2)
        y[i] = y[i - 1] + k2
    return t, y


t0 = 0
t_end = 2
h = 0.1
y0 = [1, 3]

time, y = Eyler(f, t0, t_end, h, y0)
time_rk, y_rk = RK2(f, t0, t_end, h, y0)

res = solve_ivp(f, [t0, t_end], y0, max_step=h)

plt.figure(1)
plt.plot(time, y[:, 0], label="Eyler")
plt.plot(time_rk, y_rk[:, 0], label="RK2", ls="--")
plt.plot(res.t, res.y[0, :], label="solve_ivp")
plt.legend()
plt.xlabel("Время t")
plt.ylabel("x(t)")
plt.grid()

plt.figure(2)
plt.plot(time, y[:, 1], label="Eyler")
plt.plot(time_rk, y_rk[:, 1], label="RK2", ls="--")
plt.plot(res.t, res.y[1, :], label="solve_ivp")
plt.legend()
plt.xlabel("Время t")
plt.ylabel("y(t)")
plt.grid()

plt.figure(3)
plt.plot(y[:, 0], y[:, 1], label="Eyler")
plt.plot(y_rk[:, 0], y_rk[:, 1], label="RK2", ls="--", lw=3)
plt.plot(res.y[0, :], res.y[1, :], label="solve_ivp")
plt.legend()
plt.xlabel("x(t)")
plt.ylabel("y(t)")
plt.grid()


plt.show()

import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import fsolve


def f(t, u):
    x, dx_dt = u
    return np.array([dx_dt, 5 * np.sin(t) ** 2 - 501 * dx_dt - 500 * x])


def F(y_next, y_prev, t_next):
    return y_next - y_prev - h * f(t_next, y_next)


def Eyler_neyvny(f, t0, t_end, h, u0):
    t = np.arange(t0, t_end + h, h)
    u = np.zeros([len(t), len(u0)])
    u[0] = u0
    for i in range(1, len(t)):
        y_start = u[i - 1] + h * f(t[i - 1], u[i - 1])
        u[i] = fsolve(F, y_start, args=(u[i - 1], t[i]))
    return t, u


t0 = 0
t_end = 70
h = 0.01
u0 = np.array([0, 0])
t, u = Eyler_neyvny(f, t0, t_end, h, u0)

plt.subplot(2, 2, 1)

plt.plot(t, u[:, 0])
plt.grid()

plt.subplot(2, 2, 2)
plt.plot(u[:, 0], u[:, 1])
plt.axis("equal")
plt.grid()

plt.subplot(2, 2, 3)
plt.plot(t, u[:, 1])
plt.grid()


plt.show()

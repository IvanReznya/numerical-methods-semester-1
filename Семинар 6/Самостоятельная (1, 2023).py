import matplotlib.pyplot as plt
import numpy as np


def f(t, u):
    return np.array([u[2], u[3], 0, -9.8])


def x(t):
    return 3 * t


def y(t):
    return 1 + 2 * t - 4.9 * t**2


def vx(t):
    return [3] * len(t)


def vy(t):
    return 2 - 9.8 * t


def RK2(f, t0, t_end, u0, h):
    t = np.arange(t0, t_end + h, h)
    y = np.zeros([len(t), len(u0)])
    y[0] = u0
    for i in range(1, len(t)):
        k1 = h * f(t[i - 1], y[i - 1])
        k2 = h * f(t[i - 1], y[i - 1] + k1 / 2)
        y[i] = y[i - 1] + k2
    return t, y


t0 = 0
t_end = 0.7
h = 0.01
u0 = [0, 1, 3, 2]

time_rk, u_rk = RK2(f, t0, t_end, u0, h)
x_rk, y_rk, vx_rk, vy_rk = u_rk[:, 0], u_rk[:, 1], u_rk[:, 2], u_rk[:, 3]

plt.figure(1)
plt.plot(time_rk, x_rk, label="RK2", lw=3)
plt.plot(time_rk, x(time_rk), label="Аналитическое решение", ls="--")
plt.axvline(x=0, color="black")
plt.axhline(y=0, color="black")
plt.xlabel("Время t")
plt.ylabel("x(t)")
plt.legend()
plt.grid()

plt.figure(2)
plt.plot(time_rk, y_rk, label="RK2", lw=3)
plt.plot(time_rk, y(time_rk), label="Аналитическое решение", ls="--")
plt.axvline(x=0, color="black")
plt.axhline(y=0, color="black")
plt.xlabel("Время t")
plt.ylabel("y(t)")
plt.legend()
plt.grid()

plt.figure(3)
plt.plot(time_rk, vx_rk, label="RK2", lw=3)
plt.plot(time_rk, vx(time_rk), label="Аналитическое решение", ls="--")
plt.axvline(x=0, color="black")
plt.axhline(y=0, color="black")
plt.xlabel("Время t")
plt.ylabel("$v_x(t)$")
plt.legend()
plt.grid()

plt.figure(4)
plt.plot(time_rk, vy_rk, label="RK2", lw=3)
plt.plot(time_rk, vy(time_rk), label="Аналитическое решение", ls="--")
plt.axvline(x=0, color="black")
plt.axhline(y=0, color="black")
plt.xlabel("Время t")
plt.ylabel("$v_y(t)$")
plt.legend()
plt.grid()

plt.figure(5)
plt.plot(time_rk, np.sqrt(x_rk**2 + y_rk**2), label="RK2", lw=3)
plt.plot(
    time_rk,
    np.sqrt(x(time_rk) ** 2 + y(time_rk) ** 2),
    label="Аналитическое решение",
    ls="--",
)
plt.axvline(x=0, color="black")
plt.axhline(y=0, color="black")
plt.xlabel("Время t")
plt.ylabel("$r(t)$")
plt.legend()
plt.grid()


plt.show()

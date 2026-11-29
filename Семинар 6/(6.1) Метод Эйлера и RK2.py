import matplotlib.pyplot as plt
import numpy as np


def f(t, y):
    return (2 * t + y) / (3 * t + 4 * y)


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
y0 = [1]

time, y = Eyler(f, t0, t_end, h, y0)
time_rk, y_rk = RK2(f, t0, t_end, h, y0)

plt.figure(1)
plt.plot(y, f(time, y[:, 0]), label="Eyler")
plt.plot(y_rk, f(time_rk, y_rk[:, 0]), label="RK2", ls="--")
plt.legend()
plt.xlabel("y(t)")
plt.ylabel("y'(t)")
plt.grid()

plt.figure(2)
plt.plot(time, y, label="Eyler")
plt.plot(time_rk, y_rk, label="RK2", ls="--")
plt.legend()
plt.xlabel("Время t")
plt.ylabel("y(t)")
plt.grid()


plt.show()

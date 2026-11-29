import matplotlib.pyplot as plt
import numpy as np


def f(t, y):
    return np.array([y[1], -y[0]])


def Eyler(f, t0, t_end, h, y0):
    t = np.arange(t0, t_end + h, h)
    y = np.zeros([len(t), len(y0)])
    y[0] = y0
    for i in range(1, len(t)):
        y[i] = y[i - 1] + h * f(t[i - 1], y[i - 1])
    return t, y


t0 = 0
t_end = 50
h = 0.1
y0 = [0, 1]
E = y0[1] ** 2 / 2 + y0[0] ** 2 / 2


time, y = Eyler(f, t0, t_end, h, y0)
phi = np.linspace(0, 2 * np.pi, 100)
x = np.sqrt(2 * E) * np.cos(phi)
dx_dt = np.sqrt(2 * E) * np.sin(phi)


plt.figure(1)
plt.plot(time, y[:, 0])
plt.xlabel("Время t")
plt.ylabel("x(t)")
plt.grid()

plt.figure(2)
plt.plot(time, y[:, 1])
plt.xlabel("Время t")
plt.ylabel("x'(t)")
plt.grid()

plt.figure(3)
plt.plot(y[:, 0], y[:, 1])
plt.plot(x, dx_dt)
plt.xlabel("x(t)")
plt.ylabel("x'(t)")
plt.axis("equal")
plt.axvline(x=0, color="black")
plt.axhline(y=0, color="black")
plt.grid()

plt.figure(4)
plt.plot(time, y[:, 0] ** 2 / 2)
plt.plot(time, y[:, 1] ** 2 / 2)
plt.plot(time, y[:, 0] ** 2 / 2 + y[:, 1] ** 2 / 2)
plt.xlabel("Время t")
plt.ylabel("E(t)")
plt.axvline(x=0, color="black")
plt.axhline(y=0, color="black")
plt.grid()

plt.show()

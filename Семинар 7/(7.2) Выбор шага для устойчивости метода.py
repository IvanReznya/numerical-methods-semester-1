import matplotlib.pyplot as plt
import numpy as np

a = 0.1
w0 = 3
h_max = a / w0**2


def f(t, y):
    return np.array([y[1], -(w0**2) * y[0] - a * y[1]])


def Eyler(f, t0, t_end, h, y0):
    t = np.arange(t0, t_end + h, h)
    y = np.zeros([len(t), len(y0)])
    y[0] = y0
    for i in range(1, len(t)):
        y[i] = y[i - 1] + h * f(t[i - 1], y[i - 1])
    return t, y


t0 = 0
t_end = 70
y0 = [0, 1]

time, y = Eyler(f, t0, t_end, h_max * 0.5, y0)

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
plt.xlabel("x(t)")
plt.ylabel("x'(t)")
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

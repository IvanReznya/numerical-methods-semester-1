import matplotlib.pyplot as plt
import numpy as np


def f(t, u):
    return np.array([-u[1] - u[2], u[0] + a * u[1], b + u[2] * (u[0] - c)])


def Eyler(f, t0, t_end, y0, h):
    t = np.arange(t0, t_end + h, h)
    y = np.zeros([len(t), len(y0)])
    y[0] = y0
    for i in range(1, len(t)):
        y[i] = y[i - 1] + h * f(t[i - 1], y[i - 1])
    return t, y


def RK2(f, t0, t_end, y0, h):
    t = np.arange(t0, t_end + h, h)
    y = np.zeros([len(t), len(y0)])
    y[0] = y0
    for i in range(1, len(t)):
        k1 = h * f(t[i - 1], y[i - 1])
        k2 = h * f(t[i - 1], y[i - 1] + k1 / 2)
        y[i] = y[i - 1] + k2
    return t, y


a = 0.2
b = 0.2
c = 7

t0 = 0
t_end = 200
y0 = [0.1, -0.2, 0.1]
h = 0.0001

t_e, y_e = Eyler(f, t0, t_end, y0, h)
x1, x2, x3 = y_e[:, 0], y_e[:, 1], y_e[:, 2]


fig = plt.figure(1)
ax = fig.add_subplot(111, projection="3d")
plt.plot(x1, x2, x3)
ax.scatter(y0[0], y0[1], y0[2], color="red")
ax.set_xlabel("x1")
ax.set_ylabel("x2")
ax.set_zlabel("x3")
plt.title("Трёхмерный график: (x1, x2, x3)")

plt.figure(2)
plt.plot(x1, x2)
plt.scatter(y0[0], y0[1], color="red")
plt.xlabel("x1")
plt.ylabel("x2")
plt.title("Проекция на плоскость: (x1, x2)")
plt.grid()

plt.show()

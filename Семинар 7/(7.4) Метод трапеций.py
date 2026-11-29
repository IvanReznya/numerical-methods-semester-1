import matplotlib.pyplot as plt
import numpy as np


def f(t, y):
    return np.array([y[1], -y[0]])


def Eyler(f, t0, t_end, h, y0):
    t = np.arange(t0, t_end + h, h)
    y = np.zeros([len(t), len(y0)])
    y[0] = y0
    A = np.array([[0, h / 2], [-h / 2, 0]])
    E = np.identity(2)
    A_1 = np.linalg.inv(E - A)
    for i in range(1, len(t)):
        y[i] = A_1 @ (y[i - 1] + A @ y[i - 1])
    return t, y


t0 = 0
t_end = 50
h = 0.01
y0 = [0, 1]
E = y0[1] ** 2 / 2 + y0[0] ** 2 / 2
time, u = Eyler(f, t0, t_end, h, y0)


phi = np.linspace(0, 2 * np.pi, 100)
x = np.sqrt(2 * E) * np.cos(phi)
dx_dt = np.sqrt(2 * E) * np.sin(phi)


plt.figure(1)
plt.plot(u[:, 0], u[:, 1])
plt.plot(x, dx_dt)
plt.axis("equal")
plt.axvline(x=0, color="black")
plt.axhline(y=0, color="black")
plt.xlabel("x(t)")
plt.ylabel("x'(t)")
plt.grid()


plt.figure(2)
plt.plot(time, u[:, 0])
plt.axvline(x=0, color="black")
plt.axhline(y=0, color="black")
plt.xlabel("Время t")
plt.ylabel("x(t)")
plt.grid()


plt.figure(3)
plt.plot(time, u[:, 1])
plt.axvline(x=0, color="black")
plt.axhline(y=0, color="black")
plt.xlabel("Время t")
plt.ylabel("x'(t)")
plt.grid()

plt.figure(4)
plt.plot(time, u[:, 0] ** 2 / 2)
plt.plot(time, u[:, 1] ** 2 / 2)
plt.plot(time, u[:, 0] ** 2 / 2 + u[:, 1] ** 2 / 2)
plt.axvline(x=0, color="black")
plt.axhline(y=0, color="black")
plt.xlabel("Время t")
plt.ylabel("E(t)")
plt.grid()


plt.show()

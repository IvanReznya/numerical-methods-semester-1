import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import lagrange

a = 2
b = 0.7
N = 10


def x(t):
    return a * np.cos(t)


def y(t):
    return b * np.sin(t)


t = np.linspace(0, 2 * np.pi, 100)
t_nodes = np.linspace(0, 1 * np.pi, N + 1)


x_poly = lagrange(t_nodes, x(t_nodes))
y_poly = lagrange(t_nodes, y(t_nodes))


s = np.zeros(N + 1)
for i in range(1, N + 1):
    s[i] = np.sqrt(
        (x(t_nodes[i]) - x(t_nodes[i - 1])) ** 2
        + (y(t_nodes[i]) - y(t_nodes[i - 1])) ** 2
    )
    s[i] += s[i - 1]


x_natural = lagrange(s, x(t_nodes))
y_natural = lagrange(s, y(t_nodes))
s_poly = np.linspace(s[0], s[N], 1000)

fig, ax = plt.subplots(1, 2, figsize=(13, 6))

ax[0].set_title("Интерполяция по параметру t")
ax[0].scatter(x(t_nodes), y(t_nodes), color="red")
ax[0].plot(x(t), y(t), color="orange", linestyle=":")
ax[0].plot(np.polyval(x_poly, t), np.polyval(y_poly, t))
ax[0].set(xlim=(-a * 1.5, 1.5 * a), ylim=(-b * 1.5, 1.5 * b))
ax[0].set_xlabel("x")
ax[0].set_ylabel("y")
ax[0].grid()

ax[1].set_title("Интерполяция по параметру s")
ax[1].scatter(x(t_nodes), y(t_nodes), color="red")
ax[1].plot(x(t), y(t), color="orange", linestyle=":")
ax[1].plot(np.polyval(x_natural, s_poly), np.polyval(y_natural, s_poly))
ax[1].set(xlim=(-a * 1.5, 1.5 * a), ylim=(-b * 1.5, 1.5 * b))
ax[1].set_xlabel("x")
ax[1].set_ylabel("y")
ax[1].grid()

plt.show()

import math

import matplotlib.pyplot as plt
import numpy as np

a = 1.524
e = 0.0934

e_merkuri = 0.2056
e_venera = 0.0068
e_earth = 0.0167
e_mars = 0.0934
e_jupiter = 0.0489
e_saturn = 0.0542
e_uran = 0.0472
e_neptun = 0.0086


a_merkuri = 0.387
a_venera = 0.723
a_earth = 1.000
a_mars = 1.524
a_jupiter = 5.203
a_saturn = 9.537
a_uran = 19.191
a_neptun = 30.069


N = 50
N_iter = 50


def x(E):
    return a * (np.cos(E) - e)


def y(E):
    return math.sqrt(1 - e**2) * np.sin(E)


def f(E, M):
    return E - e * np.sin(E) - M


def df(E):
    return 1 - e * np.cos(E)


def Newton(f, df, x_0, N):
    x = x_0
    for i in range(0, N + 1):
        x = x - (f(x) / df(x))
    return x


M_range = np.linspace(0, 2 * np.pi, N)
E_vals = np.zeros(N)

for i, M in enumerate(M_range):
    E_vals[i] = Newton(lambda E: f(E, M), df, E_vals[i - 1], N_iter)

X = [x(E_vals[i]) for i in range(N)]
Y = [y(E_vals[i]) for i in range(N)]

fig, ax = plt.subplots(1, 2, figsize=(12, 6))
fig.suptitle("Уравнение Кеплера")
ax[0].plot(M_range, E_vals)
# ax[0].quiver(6, 6)
ax[0].set_xlabel("M")
ax[0].set_ylabel("E(M)")
ax[1].plot(X, Y, "--")
ax[1].plot(0, 0, "--o", fillstyle="none")
ax[1].set(xlim=(-1.5 * a, 1.5 * a), ylim=(-1.5 * a, 1.5 * a))
ax[1].set_xlabel("X")
ax[1].set_ylabel("Y")


ax[0].grid()
ax[1].grid()
plt.show()

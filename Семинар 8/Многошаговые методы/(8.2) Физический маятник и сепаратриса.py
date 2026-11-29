import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import solve_ivp


def f(t, y):
    x, dx_dt = y
    return np.array([dx_dt, -np.sin(x)])


t0 = 0
tend = 10
y0 = [[1, 1], [0.5, 0.5], [-5, 2], [5, -2]]

RK = ["RK23", "RK45", "DOP853"]
Adams = ["BDF", "Radau", "LSODA"]

fig = plt.figure(1)
ax = fig.add_subplot(111, projection="3d")

for i in y0:
    solve = solve_ivp(f, [t0, tend], i, method="BDF")
    time, x, dx_dt = solve.t, solve.y[0, :], solve.y[1, :]
    plt.plot(x, dx_dt, time, color="blue")

ax.set_xlabel("x(t)")
ax.axis("equal")
ax.set_ylabel("$dx/dt(t)$")
ax.set_zlabel("t")
plt.title("Трёхмерный график: (x1, x2, x3)")

plt.show()

import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import solve_ivp


def f(t, u):
    return np.array([u[1], -3 * u[1] - u[0]])


def Eyler(f, t0, t_end, h, u0):
    t = np.arange(t0, t_end + h, h)
    u = np.zeros([len(t), len(u0)])
    u[0] = u0
    for i in range(1, len(t)):
        u[i] = u[i - 1] + h * f(t[i - 1], u[i - 1])
    return t, u


t0 = 1
t_end = 3
u0 = [-1, -1]
h = 0.1

time_e, u_e = Eyler(f, t0, t_end, h, u0)
res = solve_ivp(f, [t0, t_end], u0, max_step=h)

y_e, dy_e = u_e[:, 0], u_e[:, 1]
y_ivp, dy_ivp = res.y

plt.plot(time_e, y_e, label="Eyler", ls="--")
plt.plot(res.t, y_ivp, label="ivp")
plt.xlabel("Время t")
plt.ylabel("y(t)")
plt.grid()
plt.legend()
plt.show()

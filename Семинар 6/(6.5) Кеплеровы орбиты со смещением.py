import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import solve_ivp


def f(t, u):
    r = np.sqrt(u[0] ** 2 + u[1] ** 2)
    return np.array(
        [
            u[2],
            u[3],
            -4 * np.pi**2 * u[0] / r**3 - 0.04 * np.pi**2,
            -4 * np.pi**2 * u[1] / r**3 - 0.04 * np.pi**2,
        ]
    )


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


h = 0.0005
N = 200
t0 = 0
t_end = 5
y0 = [1, 0, 0, 2 * np.pi]

time, y = Eyler(f, t0, t_end, h, y0)
time_rk, y_rk = RK2(f, t0, t_end, h, y0)
res = solve_ivp(f, [t0, t_end], y0, max_step=h)


x_eyler, y_eyler, vx_eyler, vy_eyler = y[:, 0], y[:, 1], y[:, 2], y[:, 3]
x_rk, y_rk, vx_rk, vy_rk = y_rk[:, 0], y_rk[:, 1], y_rk[:, 2], y_rk[:, 3]
x_ivp, y_ivp, vx_ivp, vy_ivp = res.y[0, :], res.y[1, :], res.y[2, :], res.y[3, :]

plt.figure(1)
plt.plot(time, x_eyler, label="Eyler")
plt.plot(time_rk, x_rk, label="RK2", ls="--", lw=3)
plt.plot(res.t, x_ivp, label="solve_ivp")
plt.legend()
plt.xlabel("Время t")
plt.ylabel("x(t)")
plt.grid()

plt.figure(2)
plt.plot(time, y_eyler, label="Eyler")
plt.plot(time_rk, y_rk, label="RK2", ls="--", lw=3)
plt.plot(res.t, y_ivp, label="solve_ivp")
plt.legend()
plt.xlabel("Время t")
plt.ylabel("y(t)")
plt.grid()

plt.figure(3)
plt.plot(x_eyler, y_eyler, label="Eyler")
plt.plot(x_rk, y_rk, label="RK2", ls="--", lw=3)
plt.plot(x_ivp, y_ivp, label="solve_ivp")
plt.legend()
plt.xlabel("x(t)")
plt.ylabel("y(t)")
plt.axis("equal")
plt.scatter(y0[0], y0[1], color="red")
plt.grid()

plt.figure(4)

r_eyler = np.sqrt(x_eyler**2 + y_eyler**2)
r_rk = np.sqrt(x_rk**2 + y_rk**2)
r_ivp = np.sqrt(x_ivp**2 + y_ivp**2)

E_eyler = 0.5 * (vx_eyler**2 + vy_eyler**2) - 4 * np.pi**2 / r_eyler
E_rk = 0.5 * (vx_rk**2 + vy_rk**2) - 4 * np.pi**2 / r_rk
E_ivp = 0.5 * (vx_ivp**2 + vy_ivp**2) - 4 * np.pi**2 / r_ivp

plt.plot(time, E_eyler, label="Eyler")
plt.plot(time_rk, E_rk, label="RK2", ls="--", lw=2)
plt.plot(res.t, E_ivp, label="solve_ivp", lw=1)
plt.legend()
plt.xlabel("Время t")
plt.ylabel("Энергия E(t)")
plt.grid()
plt.legend()
# plt.xscale('log')


plt.show()

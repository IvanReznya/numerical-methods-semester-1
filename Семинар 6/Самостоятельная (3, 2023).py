import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import solve_ivp


def f(t, u):
    return np.array([u[2], u[3], 0, -9.8])


def ft(t, u):
    return np.array([0, 0, 0, 0])


def fy(t, u):
    return np.array([[0, 0, 1, 0], [0, 0, 0, 1], [0, 0, 0, 0], [0, 0, 0, 0]])


def Teylor(f, ft, fy, t0, t_end, h, u0):
    t = np.arange(t0, t_end + h, h)
    u = np.zeros([len(t), len(u0)])
    u[0] = u0
    for i in range(1, len(t)):
        u[i] = (
            u[i - 1]
            + h * f(t[i - 1], u[i - 1])
            + h**2
            / 2
            * (ft(t[i - 1], u[i - 1]) + fy(t[i - 1], u[i - 1]) @ f(t[i - 1], u[i - 1]))
        )
    return t, u


h = 0.01
t0 = 0
t_end = 4 / 9.8
u0 = [0, 0, -1, 2]


time, u = Teylor(f, ft, fy, t0, t_end, h, u0)
x, y, vx, vy = u[:, 0], u[:, 1], u[:, 2], u[:, 3]

res = solve_ivp(f, [t0, t_end], u0, max_step=h)
x_ivp, y_ivp, vx_ivp, vy_ivp = res.y
print(time)


plt.figure(1)
plt.plot(time, x, label="Teylor", lw=3)
plt.plot(res.t, x_ivp, label="ivp", ls="--")
plt.axvline(x=0, color="black")
plt.axhline(y=0, color="black")
plt.xlabel("Время t")
plt.ylabel("x(t)")
plt.legend()
plt.grid()

plt.figure(2)
plt.plot(time, y, label="Teylor", lw=3)
plt.plot(res.t, y_ivp, label="ivp", ls="--")
plt.axvline(x=0, color="black")
plt.axhline(y=0, color="black")
plt.xlabel("Время t")
plt.ylabel("y(t)")
plt.legend()
plt.grid()

plt.figure(3)
plt.plot(time, vx, label="Teylor", lw=3)
plt.plot(res.t, vx_ivp, label="ivp", ls="--")
plt.axvline(x=0, color="black")
plt.axhline(y=0, color="black")
plt.xlabel("Время t")
plt.ylabel("$v_x(t)$")
plt.legend()
plt.grid()

plt.figure(4)
plt.plot(time, vy, label="Teylor", lw=3)
plt.plot(res.t, vy_ivp, label="ivp", ls="--")
plt.axvline(x=0, color="black")
plt.axhline(y=0, color="black")
plt.xlabel("Время t")
plt.ylabel("$v_y(t)$")
plt.legend()
plt.grid()


plt.show()

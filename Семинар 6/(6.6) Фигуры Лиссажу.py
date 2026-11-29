import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import solve_ivp


def f(t, u):
    return np.array([u[2], u[3], -(w1**2) * u[0], -(w2**2) * u[1]])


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


h = 0.0001
t0 = 0
t_end = 10


w = [(1, 2), (3, 2), (3, 4)]
for w1, w2 in w:
    t_eyler, res_eyler = Eyler(f, t0, t_end, [1, 0, 0, w2], h)
    t_rk, res_rk = RK2(f, t0, t_end, [1, 0, 0, w2], h)
    res = solve_ivp(f, [t0, t_end], [1, 0, 0, w2], max_step=h)

    x_eyler, y_eyler = res_eyler[:, 0], res_eyler[:, 1]
    x_rk, y_rk = res_rk[:, 0], res_rk[:, 1]
    x_ivp, y_ivp, vx, vy = res.y

    plt.plot(x_eyler, y_eyler, label=f"Eyler {(w1, w2)}")
    plt.plot(x_rk, y_rk, label=f"RK2 {(w1, w2)}")
    plt.plot(x_ivp, y_ivp)


plt.legend()
plt.grid()
plt.show()

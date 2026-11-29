import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import newton

a, b = 5, 1 / 4


def f(t, u):
    return np.array([u[1], -u[0] * (1 + a * np.sin(b * t) ** 2)])


def Eyler(f, t, h, u):
    return u + h * f(t, u)


def RK2(f, t, h, u):
    k1 = h * f(t, u)
    k2 = h * f(t + (h / 2), u + (k1 / 2))
    return u + k2


def F(y, yn, t, tn, tn_1, yn_1, tn_2, yn_2):
    return (
        y
        - yn
        - (h / 24) * (9 * f(t, y) + 19 * f(tn, yn) - 5 * f(tn_1, yn_1) + f(tn_2, yn_2))
    )


def Adams(f, t0, tn, h, u0):
    t = np.arange(t0, tn + h, h)
    u = np.zeros([len(t), len(u0)])
    u[0] = u0

    u[1] = RK2(f, t[0], h, u[0])
    u[2] = RK2(f, t[1], h, u[1])

    for i in range(3, len(t)):
        u[i] = newton(
            F,
            u[i - 1],
            args=(u[i - 1], t[i], t[i - 1], t[i - 2], u[i - 2], t[i - 3], u[i - 3]),
        )

    return t, u


t0, tn = 0, 10
u0 = [1, 0]
h = 0.01

t, u = Adams(f, t0, tn, h, u0)
x = u[:, 0]
solve = solve_ivp(f, [t0, tn], u0, max_step=h)

plt.plot(t, x)
plt.plot(solve.t, solve.y[0, :], linestyle="--", lw=3)

plt.show()

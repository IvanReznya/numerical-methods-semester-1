import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import solve_ivp


def f_1(x, u):
    y, dy_dx = u
    return np.array([dy_dx, dy_dx / x + 3 * y / x**2 + 1 / x * np.log(x) - 1])


def f_2(x, u):
    y, dy_dx = u
    return np.array([dy_dx, dy_dx / x + 3 * y / x**2])


def Shoot_method(f_1, f_2, x0, xn, A, B):
    x = np.linspace(x0, xn, 1000)
    u = solve_ivp(f_1, [x0, xn], [A, 0], t_eval=x)
    v = solve_ivp(f_2, [x0, xn], [0, 1], t_eval=x)
    u_b = u.y[0, -1]
    v_b = v.y[0, -1]
    s = (B - u_b) / v_b
    return x, u.y[0, :] + s * v.y[0, :]


A = -1
B = 1
x0 = 1
xn = 2

x, y = Shoot_method(f_1, f_2, x0, xn, A, B)

plt.plot(x, y)
plt.grid()
plt.show()

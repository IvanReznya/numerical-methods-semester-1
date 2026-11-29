import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import solve_bvp, solve_ivp


def f(x, y):
    y, dy_dx = y
    return np.array([dy_dx, dy_dx * np.sin(x) + (1 + x) * y / x**2 + np.arctan(x)])


def f_o(x, y):
    y, dy_dx = y
    return np.array([dy_dx, dy_dx * np.sin(x) + (1 + x) * y / x**2 + np.arctan(x)])


def Shoot_method(f, f_o, A, B, x0, x_end):
    x = np.linspace(x0, x_end, 1000)
    u = solve_ivp(f, [x0, x_end], [A, 0], t_eval=x)
    v = solve_ivp(f_o, [x0, x_end], [0, 1], t_eval=x)
    u_b = u.y[0, -1]
    v_b = v.y[0, -1]
    s = (B - u_b) / v_b
    return u.t, u.y[0, :] + s * v.y[0, :]


A = 0
B = 1
x0 = 1
x_end = 2

x, y = Shoot_method(f, f_o, A, B, x0, x_end)
plt.plot(x, y)


def bc(ya, yb):
    return np.array([ya[0], yb[0] - 1])


x = np.linspace(x0, x_end, 100)
y_start = np.zeros((2, len(x)))
y_start[0] = x - 1
y_start[1] = 1

solve = solve_bvp(f, bc, x, y_start)
plt.plot(x, solve.sol(x)[0], ls="--")

plt.grid()
plt.show()

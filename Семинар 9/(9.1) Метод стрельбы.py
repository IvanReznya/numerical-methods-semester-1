import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import newton


def f(t, y):
    y, dy_dx = y
    return np.array([dy_dx, -np.exp(y)])


x0 = 0
xend = 1
A = 0
B = 0
s1 = 10
s2 = 1


def Shoot_method(f, x0, xend, A, B, s0):
    def F(s):
        solve = solve_ivp(f, [x0, xend], [A, s], max_step=0.01)
        return solve.y[0, -1] - B

    s = newton(F, s0)
    solve = solve_ivp(f, [x0, xend], [A, s], max_step=0.01)
    return solve.t, solve.y


x, y = Shoot_method(f, x0, xend, A, B, s1)
x1, y1 = Shoot_method(f, x0, xend, A, B, s2)

plt.plot(x, y[0, :])
plt.plot(x1, y1[0, :])
plt.grid()
plt.show()

import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import solve_ivp

a = 5
b = 1 / 4


def f(t, y):
    return np.array([y[1], -y[0] * (1 + a * np.sin(b * t) ** 2)])


def Predictor_corrector(f, t0, tend, y0, h):
    t = np.arange(t0, tend + h, h)
    y = np.zeros([len(t), len(y0)])
    y[0] = y0
    for i in range(1, len(t)):
        p = y[i - 1] + h * f(t[i - 1], y[i - 1])
        y[i] = y[i - 1] + h / 2 * (f(t[i - 1], y[i - 1]) + f(t[i], p))
    return t, y


t0 = 0
tend = 10
y0 = [1, 0]
h = 0.01

time, y = Predictor_corrector(f, t0, tend, y0, h)

solve = solve_ivp(f, [t0, tend], y0, max_step=h)

plt.plot(time, y[:, 0], label="Predictor_corrector")
plt.plot(solve.t, solve.y[0, :], label="solve_ivp", ls="--")
plt.grid()
plt.legend()
plt.show()

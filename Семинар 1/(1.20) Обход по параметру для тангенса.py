import matplotlib.pyplot as plt
import numpy as np

N = 100


def f(x, mu):
    return x - np.atan(x / mu)


def df(x, mu):
    return 1 - 1 / (mu * (1 + (x**2 / mu**2)))


def Newton(f, df, x_0, N):
    x = np.zeros(N)
    x[0] = x_0
    x[1] = x[0] - f(x[0]) / df(x[0])
    n = 1
    while abs(f(x[n]) / f(x[0])) > 1e-4:
        x[n + 1] = x[n] - f(x[n]) / df(x[n])
        n += 1
    return x[n]


mu_range = np.linspace(0.001, 1.5, N)
x_vals = np.ones(N)

for i, mu in enumerate(mu_range):
    x_vals[i] = Newton(lambda x: f(x, mu), lambda x: df(x, mu), x_vals[i - 1], N)

plt.plot(mu_range, x_vals, color="red")
plt.axhline(y=0, color="black")
plt.axvline(x=0, color="black")
plt.grid()
plt.show()

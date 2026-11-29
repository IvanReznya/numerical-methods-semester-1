import matplotlib.pyplot as plt
import numpy as np

N = 100
R = 0.082
a = 3.592
b = 0.04267
T = 300


def f(v, p):
    return (p + a / v**2) * (v - b) - R * T


def f_id(v, p):
    return p * v - R * T


def df(v, p):
    return p - a / v**2 + (2 * a * b) / v**3


def df_id(v, p):
    return p


def Newton(f, df, x_0, N):
    x = np.zeros(N)
    x[0] = x_0
    x[1] = x[0] - f(x[0]) / df(x[0])
    n = 1
    while abs(f(x[n]) / f(x[0])) > 1e-4:
        x[n + 1] = x[n] - f(x[n]) / df(x[n])
        n += 1
    return x[n]


p_range = np.linspace(1, 100, N)
x_vals = np.ones(N)

for i, p in enumerate(p_range):
    x_vals[i] = Newton(lambda v: f(v, p), lambda v: df(v, p), x_vals[i - 1], N)


x_vals_id = np.ones(N)
for i, p in enumerate(p_range):
    x_vals_id[i] = Newton(
        lambda v: f_id(v, p), lambda v: df_id(v, p), x_vals_id[i - 1], N
    )

plt.plot(p_range, x_vals, color="red")
plt.plot(p_range, x_vals_id)
plt.axhline(y=0, color="black")
plt.axvline(x=0, color="black")
plt.yscale("log")
plt.xlabel("v")
plt.ylabel("log(p)")
plt.grid()
plt.show()

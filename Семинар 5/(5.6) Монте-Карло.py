import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import dblquad

N = 4000


def f(x, y):
    return y * np.e ** (2 * x)


def x1(y):
    return 0


def x2(y):
    return np.sqrt(1 - (y - 1) ** 2)


r = np.random.uniform(0, 1, N)
phi = np.random.uniform(-np.pi / 2, 0, N)

x = r * np.cos(phi)
y = r * np.sin(phi) + 1
plt.scatter(x, y)

I = 0
for i in range(N):
    I += (np.pi / (2 * N)) * f(x[i], y[i]) * r[i]

I_quad, error_quad = dblquad(f, 0, 1, x1, x2)
error = abs(I - I_quad)

print(I, I_quad, error, 1 / np.sqrt(N))
plt.show()

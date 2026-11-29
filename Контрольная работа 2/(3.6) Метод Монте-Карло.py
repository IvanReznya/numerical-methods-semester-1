import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import dblquad

N = 6000


def f(x, y):
    return y * np.exp(x)


def x_left(y):
    return 0


def x_right(y):
    return np.sqrt(1 - (y - 1) ** 2)


res_1, error = dblquad(f, 0, 1, x_left, x_right)
print(res_1)

r = np.random.uniform(0, 1, N)
phi = np.random.uniform(-np.pi / 2, 0, N)
x = r * np.cos(phi)
y = 1 + r * np.sin(phi)

area = np.pi / 2
res = area / N * np.sum(f(x, y) * r)
print(res)
print(f"Ошибка = {abs(res_1 - res)}, в теории  должна быть: {1 / np.sqrt(N)}")

plt.scatter(x, y)
plt.axis("equal")
plt.show()

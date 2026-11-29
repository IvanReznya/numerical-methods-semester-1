import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import dblquad

N = 3000


def f(x, y):
    return y * np.cos(x)


def x_left(y):
    return 2 - np.sqrt(4 - y**2)


def x_right(y):
    return 2


res_1, error = dblquad(f, 0, 2, x_left, x_right)
print(res_1)

r = np.random.uniform(0, 2, N)
phi = np.random.uniform(np.pi / 2, np.pi, N)
x = 2 + r * np.cos(phi)
y = r * np.sin(phi)

area = np.pi
res = area / N * sum((f(x, y) * r))
plt.scatter(x, y)
print(res)
print(f"Ошибка = {abs(res_1 - res)}, в теории  должна быть: {1 / np.sqrt(N)}")
plt.show()

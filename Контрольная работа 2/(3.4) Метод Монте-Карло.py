import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import dblquad

N = 5000


def f(x, y):
    return (x + 1) * y**2


def x_left(y):
    return 0


def x_right(y):
    return np.sqrt(9 - y**2)


res_1, error = dblquad(f, 0, 3, x_left, x_right)
print(res_1)


r = np.random.uniform(0, 3, N)
phi = np.random.uniform(0, np.pi / 2, N)
x = r * np.cos(phi)
y = r * np.sin(phi)

area = 3 / 2 * np.pi
res = area / N * sum((f(x, y) * r))
plt.scatter(x, y)
print(res)
print(f"Ошибка = {abs(res_1 - res)}, в теории  должна быть: {1 / np.sqrt(N)}")
plt.show()

import matplotlib.pyplot as plt
import numpy as np


def sin_series(x):

    pi = np.pi
    x_norm = x % (2 * pi)
    if x_norm > pi:
        x_norm -= 2 * pi
    elif x_norm < -pi:
        x_norm += 2 * pi

    k = 0
    res = 0
    a = x_norm
    eps = 1e-16
    while abs(a) > eps:
        res += a
        k += 1
        a *= -(x_norm**2) / (2 * k * (2 * k + 1))
    return res


X = np.arange(-60, 60, 0.01)

sin_val = [sin_series(x) for x in X]
cos_val = [sin_series(x + 0.5 * np.pi) for x in X]


plt.axhline(0, color="black")
plt.axvline(x=0, color="black")
plt.title("Сравнение ряда синуса и нат оящего sin(x)")
plt.xlabel("x")
plt.ylabel("sin(x)")
plt.ylim(-10, 10)
plt.xlim(-10, 10)
# plt.plot(X, np.sin(X))
# plt.plot(X, np.cos(X))
plt.plot(X, sin_val, linestyle="-", color="red", label="sin(x)")
plt.plot(X, cos_val, linestyle="-", color="green", label="cos(x)")
plt.legend()
plt.grid()
plt.show()

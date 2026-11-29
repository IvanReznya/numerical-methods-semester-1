import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import lagrange

N = 4


def f(x):
    return np.sin(x)


x_1 = np.linspace(0, 0.5 * np.pi, 100)
x_2 = np.linspace(0, 2 * np.pi, 100)
x_cheb_1 = np.array(
    [
        (0 + np.pi * 0.5) / 2
        + (0.5 * np.pi - 0) / 2 * np.cos(((2 * i + 1) * np.pi) / (2 * (N + 1)))
        for i in range(N + 1)
    ]
)
x_cheb_2 = np.array(
    [
        (0 + 2 * np.pi) / 2
        + (2 * np.pi - 0) / 2 * np.cos(((2 * i + 1) * np.pi) / (2 * (N + 1)))
        for i in range(N + 1)
    ]
)
x_uniform = np.linspace(0, 2 * np.pi, N + 1)

x_poly_1 = lagrange(x_cheb_1, f(x_cheb_1))
x_poly_2 = lagrange(x_cheb_2, f(x_cheb_2))
x_poly_uniform = lagrange(x_uniform, f(x_uniform))


# plt.scatter(x_cheb_1, f(x_cheb_1), color = 'blue')
plt.scatter(x_cheb_2, f(x_cheb_2), color="red")
# plt.plot(x_1, f(x_1))
plt.plot(x_1, np.polyval(x_poly_1, x_1), linestyle="--")
plt.plot(x_2, f(x_2), linestyle="-.", label="Функция sin(x)")
plt.plot(x_2, np.polyval(x_poly_2, x_2), linestyle=":", label="Инетрполяция Чебышева")
plt.plot(x_2, np.polyval(x_poly_uniform, x_2), label="Равномерная интерполяция")

plt.axvline(x=0, color="black")
plt.axhline(y=0, color="black")
plt.ylim(-2, 2)
plt.xlim(-1, 7)
plt.legend()
plt.grid()
plt.show()

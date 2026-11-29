import cmath

import matplotlib.pyplot as plt
import numpy as np

a = 1
b = 1e-16
c = 1


def f(x):
    return a * x**2 + b * x + c


def roots_1(a, b, c):
    x_1 = np.complex64((-b - cmath.sqrt(b**2 - 4 * a * c)) / (2 * a))
    x_2 = np.complex64((-b + cmath.sqrt(b**2 - 4 * a * c)) / (2 * a))
    return x_1, x_2


def roots_2():
    x_1 = np.complex64((2 * c) / (-b + cmath.sqrt(b**2 - 4 * a * c)))
    x_2 = np.complex64((2 * c) / (-b - cmath.sqrt(b**2 - 4 * a * c)))
    return x_1, x_2


x_1_1, x_2_1 = roots_1(a, b, c)
x_1_2, x_2_2 = roots_2()

X = np.arange(-10, 10, 0.01)
plt.axvline(x=0, color="black")
plt.axhline(0, color="black")
plt.scatter(x=x_1_1.real, y=x_1_1.imag)
plt.scatter(x=x_1_2.real, y=x_1_2.imag)
plt.scatter(x=x_2_1.real, y=x_2_1.imag)
plt.scatter(x=x_2_2.real, y=x_2_2.imag)
plt.axvline(x=x_1_1, linestyle="--", color="red")
plt.axvline(x=x_2_1, linestyle="--", color="red")
plt.axvline(x=x_1_2, linestyle=":", color="green")
plt.axvline(x=x_2_2, linestyle=":", color="green")
plt.xlim(-2, 2)
plt.ylim(-5, 5)
plt.plot(X, f(X))


print(x_1_1)
print(x_1_2)
print(x_2_1)
print(x_2_2)

plt.grid()
plt.show()

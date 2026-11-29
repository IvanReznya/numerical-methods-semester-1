import matplotlib.pyplot as plt
import numpy as np


def f(x):
    return x**7 - 7 * x**6 + 21 * x**5 - 35 * x**4 + 35 * x**3 - 21 * x**2 + 7 * x - 1


def g(x):
    return (x - 1) ** 7


X = np.arange(0.988, 1.012, 0.0001)


plt.plot(X, f(X), color="red")
plt.plot(X, g(X), color="green")
plt.axhline(0, color="black")
plt.axvline(x=0, color="black")
plt.xlim(0.988, 1.012)
plt.ylim(-4e-14, 4e-14)
plt.grid()
plt.show()

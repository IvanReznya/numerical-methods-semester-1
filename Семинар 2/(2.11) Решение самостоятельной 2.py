import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import lagrange

N = 5


def f(x):
    return np.cos(3 * x - 1)


x_cheb = np.array(
    [
        (2 + 3) * 0.5 + (3 - 2) * 0.5 * np.cos(((2 * i + 1) * np.pi) / (2 * N))
        for i in range(N)
    ]
)

x = np.linspace(2, 3, 100)

poly = lagrange(x_cheb, f(x_cheb))

plt.scatter(x_cheb, f(x_cheb), color="red")
plt.plot(x, poly(x))
plt.plot(np.linspace(0, 3, 100), f(np.linspace(0, 3, 100)), linestyle="-.", lw=0.9)
plt.axhline(y=0, color="black")
plt.axvline(x=0, color="black")
plt.grid()
plt.show()

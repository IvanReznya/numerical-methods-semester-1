import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import lagrange

N = 51
a = 0
b = 1


def f(x):
    return (np.exp(3 * x) * np.sin(200 * x**2)) / (1 + 20 * x**2)


x = np.linspace(0, 1, 1000)

error_cheb = []
for n in range(51, 211, 10):
    x_cheb = np.array(
        [
            (a + b) * 0.5 + (b - a) * 0.5 * np.cos((2 * i + 1) * np.pi / (2 * (n + 1)))
            for i in range(n + 1)
        ]
    )
    p_cheb = lagrange(x_cheb, f(x_cheb))
    error_cheb.append(max(abs(p_cheb(x) - f(x))))

N = np.arange(51, 211, 10)
plt.plot(N, error_cheb)
plt.grid()

plt.yscale("log")
plt.show()

# plt.plot(x, f(x))
# plt.plot(x, np.polyval(p_cheb, x))
# plt.scatter(x_cheb, f(x_cheb), color = 'red')
# plt.axvline(x = 0, color = 'black')
# plt.axhline(y = 0, color = 'black')
# plt.ylim(-1.5, 1.5)
# plt.grid()
# plt.show()

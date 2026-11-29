import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import lagrange

N = 10


def f(x):
    return 1 / (1 + 25 * x**2)


x = np.linspace(-1, 1, 100)
x_uniform = np.linspace(-1, 1, N + 1)
x_cheb = np.array([np.cos(((2 * i + 1) * np.pi) / (2 * (N + 1))) for i in range(N + 1)])


p_uniform = lagrange(x_uniform, f(x_uniform))
p_cheb = lagrange(x_cheb, f(x_cheb))

plt.scatter(x_cheb, f(x_cheb), color="red")
# plt.scatter(x_uniform, f(x_uniform), color = 'green')
plt.plot(x, f(x))
plt.plot(x, p_uniform(x))
plt.plot(x, p_cheb(x))
plt.axvline(x=0, color="black")
plt.axhline(y=0, color="black")
plt.grid()
plt.savefig("runge_interpolation.pdf", dpi=300)
plt.show()

2

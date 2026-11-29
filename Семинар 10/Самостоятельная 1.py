import matplotlib.pyplot as plt
import numpy as np


def y(t):
    return 2 * np.sin(t) - 4 * np.cos(t) - np.sin(5 * t)


def DFT(y):
    N = len(y)
    Y = np.zeros(N, dtype=complex)
    for n in range(N):
        for k in range(N):
            Y[n] += y[k] * np.exp(-2j * np.pi * n * k / N)
    return Y


T = 10
N = 1000

t = np.linspace(0, T, N, endpoint=False)
w = 2 * np.pi / T * np.arange(0, N)

Y = DFT(y(t))

plt.plot(w, abs(Y) / N)
plt.xlim(0, 6)
plt.axhline(y=1 / 2, color="red")
plt.axhline(y=np.sqrt(5), color="red")
plt.grid()
plt.show()

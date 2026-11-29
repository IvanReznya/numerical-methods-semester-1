import matplotlib.pyplot as plt
import numpy as np

N_max = 20


def rec(N_max):
    y = np.zeros(N_max + 1)
    y[0] = 1
    y[1] = -1
    for k in range(1, N_max):
        y[k + 1] = y[k] + 12 * y[k - 1] + 3 * k**2 - 1 / 4**k
    k = np.arange(0, N_max + 1)
    return k, y


def rec_num(N_max):
    y = np.zeros(N_max + 1)
    for k in range(N_max + 1):
        y[k] = (
            2165 / 2912 * (-3) ** k
            + 187 / 315 * 4**k
            - 103 / 288
            - 13 / 24 * k
            - 1 / 4 * k**2
            + 4 / 195 * 1 / 4**k
        )
    k = np.arange(0, N_max + 1)
    return k, y


k_1, y_1 = rec(N_max)
k_2, y_2 = rec_num(N_max)

plt.plot(k_1, y_1)
plt.plot(k_2, y_2, lw=3, linestyle="--")
plt.grid()
plt.xlim(-2, 20)
plt.ylim(-2, 50)
plt.show()

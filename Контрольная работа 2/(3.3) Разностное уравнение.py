import matplotlib.pyplot as plt
import numpy as np

N_max = 20


def rec(N_max):
    y = np.zeros(N_max + 1)
    y[0] = -1
    y[1] = 1
    for k in range(1, N_max):
        y[k + 1] = 2 * y[k] - 2 * y[k - 1] + k * np.log(2) - k**2
    k = np.arange(0, N_max + 1)
    return k, y


def rec_num(N_max):
    y = np.zeros(N_max + 1)
    for k in range(N_max + 1):
        y[k] = (
            (np.sqrt(2)) ** k
            * (
                (-2 - np.log(2)) * np.cos(np.pi * k / 4)
                + (5 - np.log(2)) * np.sin(np.pi * k / 4)
            )
            - k**2
            + (np.log(2) - 2) * k
            + (1 + np.log(2))
        )
    k = np.arange(0, N_max + 1)
    return k, y


k_1, y_1 = rec(N_max)
k_2, y_2 = rec_num(N_max)

plt.plot(k_1, y_1)
plt.plot(k_2, y_2, lw=3, linestyle="--")
plt.grid()

plt.show()

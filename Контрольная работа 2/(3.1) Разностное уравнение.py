import matplotlib.pyplot as plt
import numpy as np

N_max = 30


def rec(N_max):
    y = np.zeros(N_max + 1)
    y[0] = 1
    y[1] = 2
    for k in range(1, N_max):
        y[k + 1] = 2 * y[k] + 8 * y[k - 1] + k / 2 - np.sin(k)
    k = np.arange(0, N_max + 1)
    return k, y


def rec_num(N_max):
    y = np.zeros(N_max + 1)
    for k in range(N_max + 1):
        y[k] = 1 / 3 * (-2) ** k + 2 / 3 * 4**k
    k = np.arange(0, N_max + 1)
    return k, y


k_1, y_1 = rec(N_max)
k_2, y_2 = rec_num(N_max)

plt.plot(k_1, y_1)
# plt.plot(k_2, y_2, lw = 3, linestyle = '--')
plt.grid()
plt.show()

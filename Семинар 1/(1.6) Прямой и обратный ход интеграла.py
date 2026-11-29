import matplotlib.pyplot as plt
import numpy as np

N = 50
results_up = np.zeros(N + 1)
results_up[0] = 1 - 1 / np.e
for i in range(1, N + 1):
    results_up[i] = 1 - i * (results_up[i - 1])


results_down = np.zeros(N + 1)
results_down[N] = 0
for i in range(0, N, -1):
    results_down[i] = (1 - results_down[i + 1]) / (i + 1)


plt.plot(np.arange(0, N + 1, 1), results_up, label="Прямой ход")
plt.plot(np.arange(0, N + 1, 1), results_down, label="Обратный ход")
plt.ylim(-10, 10)
plt.legend()
plt.grid()
plt.show()

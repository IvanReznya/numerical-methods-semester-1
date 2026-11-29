import matplotlib.pyplot as plt
import numpy as np

x = [1, 2, 4]
y = [-1, -2, 1]

S = [[-1, 11, -3 / 4, 3 / 4], [-2, -3 / 4, 3 / 2, -5 / 4]]

for i in range(len(x) - 1):
    x_plot = np.linspace(x[i], x[i + 1])
    plt.plot(
        x_plot,
        S[i][0]
        + S[i][1] * (x_plot - x[i])
        + S[i][2] * (x_plot - x[i]) ** 2
        + S[i][3] * (x_plot - x[i]) ** 3,
        color="red",
    )

plt.show()

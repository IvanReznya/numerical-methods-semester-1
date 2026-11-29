import matplotlib.pyplot as plt
import numpy as np


def df_h(n):
    h = 10.0 ** (-n)
    return (np.exp(1 + h) - np.exp(1)) / (h)


res = []
X = np.arange(1, 17, 1)
for i in X:
    res.append(df_h(i))

minimum = [abs(np.e - i) for i in res]
m = min(minimum)
n = minimum.index(m)

plt.figure(0, (11, 7))
plt.plot(X, res, label="Полученное значение в зависимости от n")
plt.axhline(0, color="black")
plt.axvline(x=0, color="black")
plt.axhline(
    np.e,
    linestyle=":",
    color="red",
    label=f"Точное значение (наименьшее отклонение достигается при N = {n}",
)
plt.xlabel("n")
plt.ylabel("df_n(x)")
plt.title(
    "Грфик зависимости производной экспоненты в точке x = 1 в зависимости от величины приращения аргумента"
)
plt.legend()
plt.grid()
plt.show()

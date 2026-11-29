import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import lagrange

N = 3
a = 0
b = 1.2


def f(x):
    return np.cos(x)


x_for_print = np.linspace(a, b, 1000)


fig, ax = plt.subplots(1, 2, figsize=(12, 6))
for n in range(1, N + 1):
    x_cheb = np.array(
        [
            (a + b) * 0.5 + (b - a) * 0.5 * np.cos((2 * i + 1) * np.pi / (2 * (n + 1)))
            for i in range(n + 1)
        ]
    )
    p_cheb = lagrange(x_cheb, f(x_cheb))
    error_cheb = np.abs(p_cheb(x_for_print) - f(x_for_print))
    ax[1].plot(x_for_print, error_cheb, label=f"Чебышев: n = {n}")

    x_uniform = np.linspace(a, b, n + 1)
    p_uniform = lagrange(x_uniform, f(x_uniform))
    error_uniform = np.abs(p_uniform(x_for_print) - f(x_for_print))
    ax[1].plot(
        x_for_print, error_uniform, linestyle="--", label=f"Равномерное: n = {n}"
    )

    ax[0].plot(x_for_print, f(x_for_print), color="red")
    ax[0].plot(x_for_print, np.polyval(p_cheb, x_for_print))
    ax[0].plot(x_for_print, np.polyval(p_uniform, x_for_print), linestyle="--")

    print(
        f"Максимальная ошибка интерполяции по узлам Чебышева при n = {n} равна {max(error_cheb)}"
    )
    print(
        f"Максимальная ошибка интерполяции по равномерному разбиению при n = {n} равна {max(error_uniform)}"
    )

ax[0].set_title("Графики полиномов")
ax[1].set_title("Графики ошибок при фиксированных x")


ax[0].axvline(x=0, color="black")
ax[0].axhline(y=0, color="black")
ax[1].axvline(x=0, color="black")
ax[1].axhline(y=0, color="black")

ax[0].set_xlabel("x")
ax[0].set_ylabel("$cos(x)$")
ax[1].set_xlabel("x")
ax[1].set_ylabel("$|cos(x) - P_n(x)|$")


ax[1].legend()
ax[0].grid()
ax[1].grid()
plt.show()

import matplotlib.pyplot as plt
import numpy as np
from scipy.fft import fft
from scipy.integrate import solve_ivp


def f(t, y):
    y, dy_dt = y
    return np.array([dy_dt, -(w0**2) * y])


T = 10
w0 = 4
N1 = 1024
N2 = 5 * N1

x1 = np.linspace(0, T, N1, endpoint=False)
x2 = np.linspace(0, T, N2, endpoint=False)
w1 = 2 * np.pi / T * np.arange(0, N1)
w2 = 2 * np.pi / T * np.arange(0, N2)
solve1 = solve_ivp(f, [0, T], [1, 2], t_eval=x1)
solve2 = solve_ivp(f, [0, T], [1, 2], t_eval=x2)
time1, y1 = solve1.t, solve1.y[0, :]
time2, y2 = solve2.t, solve2.y[0, :]

Y1 = fft(y1)
Y2 = fft(y2)


plt.figure(figsize=(14, 7))

plt.subplot(1, 3, 1)
plt.plot(time2, y2)
plt.title("График решения")
plt.xlabel("Время t")
plt.ylabel("y(t)")
plt.grid()

plt.subplot(1, 3, 2)
plt.plot(w1, abs(Y1), label=f"N = {N1}")
plt.title("Спектрограмма")
plt.xlabel("Частоты w")
plt.ylabel("|fft(y)|")
plt.legend()
plt.grid()

plt.subplot(1, 3, 3)
plt.plot(w1, abs(Y1), label=f"N = {N1}")
plt.plot(w2, abs(Y2), label=f"N = {N2}")
plt.title("Спектрограмма (вблизи)")
plt.xlabel("Частоты w")
plt.ylabel("|fft(y)|")
plt.axvline(x=w0, color="red")
plt.xlim(0, 10)
plt.legend()
plt.grid()

plt.tight_layout()
plt.show()

import matplotlib.pyplot as plt
import numpy as np
from scipy.fft import fft
from scipy.integrate import solve_ivp


def f(t, y):
    y, dy_dt = y
    return np.array([dy_dt, np.sin(np.pi * t) - y - dy_dt])


T = 100
N = 1024
t = np.linspace(0, T, N)
w = 2 * np.pi / T * np.arange(0, N)
solve = solve_ivp(f, [0, T], [0, 1], t_eval=t)

y, dy_dt = solve.y
time = solve.t

Y = fft(y)
plt.figure(figsize=(13, 7))

plt.subplot(2, 2, 1)
plt.plot(time, y)
plt.title("Вектор y")
plt.xlabel("Время t")
plt.ylabel("y(t)")
plt.grid()


plt.subplot(2, 2, 2)
plt.plot(time, dy_dt)
plt.title("Вектор dy_dt")
plt.xlabel("Время t")
plt.ylabel("y'(t)")
plt.grid()


plt.subplot(2, 2, 3)
plt.plot(y, dy_dt)
plt.title("Фазовый портрет")
plt.xlabel("y(t)")
plt.ylabel("y'(t)")
plt.grid()

plt.subplot(2, 2, 4)
plt.plot(w, abs(Y))
plt.title("Спектрограмма")
plt.xlabel("w")
plt.ylabel("fft(y)")
plt.grid()
plt.xlim(0, 5)
plt.axvline(x=np.pi, color="red")


plt.tight_layout()

plt.show()

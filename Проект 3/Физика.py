import matplotlib.pyplot as plt
import numpy as np
from scipy.fft import fft
from scipy.integrate import solve_ivp


def f(t, u):
    return np.array([u[1], -3 * u[0] + 2 * u[2], u[3], u[0] - 2 * u[2]])


def x1(t):
    return 2 / 3 * np.cos(2 * t) + 1 / 3 * np.cos(t)


def x2(t):
    return -1 / 3 * np.cos(2 * t) + 1 / 3 * np.cos(t)


t0, tn = 0, 50 * np.pi
N = 1024
u0 = [1, 0, 0, 0]

t = np.linspace(t0, tn, N)
solve = solve_ivp(f, [t0, tn], u0, t_eval=t)
x11, dx1, x21, dx2 = solve.y

Y1, Y2 = fft(x11), fft(x21)
Yx1, Yx2 = fft(x1(t)), fft(x2(t))

cn1, cn2 = abs(Y1) / N, abs(Y2) / N
cnx1, cnx2 = abs(Yx1) / N, abs(Yx2) / N

w = 2 * np.pi / tn * np.arange(N)


plt.figure(figsize=(13, 7))


plt.subplot(1, 2, 1)

plt.plot(w, cn1)
plt.plot(w, cnx1, ls="--")
plt.xlim(0, 3)
plt.axvline(x=1, color="red", ls="--")
plt.axvline(x=2, color="red", ls="--")
plt.title("Спектрограмма для x1")
plt.xlabel("Частоты w")
plt.ylabel("$X_1$")
plt.grid()

plt.subplot(1, 2, 2)

plt.plot(w, cn2)
plt.plot(w, cnx2, ls="--")
plt.xlim(0, 3)
plt.axvline(x=1, color="red", ls="--")
plt.axvline(x=2, color="red", ls="--")
plt.title("Спектрограмма для x2")
plt.xlabel("Частоты w")
plt.ylabel("$X_2$")
plt.grid()

plt.tight_layout()


plt.show()

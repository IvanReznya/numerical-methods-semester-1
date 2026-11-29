import matplotlib.pyplot as plt
import numpy as np

GM_E = 3.986e5
GM_M = 4.905e3
R_EM = 384400.0
R_E = 6371.0
h = 500.0
T = 20 * 24 * 3600
r_corr = 3000

Omega = np.sqrt(GM_E / R_EM**3)


r0 = R_E + h
v0_nhoo = np.sqrt(GM_E * 1.45 / r0)


def equations(t, state):
    x, y, vx, vy = state

    r_E = np.sqrt(x**2 + y**2)
    r_M = np.sqrt((x - R_EM) ** 2 + y**2)

    # Ускорения
    ax = 2 * Omega * vy + Omega**2 * x - GM_E / r_E**3 * x - GM_M / r_M**3 * (x - R_EM)

    ay = -2 * Omega * vx + Omega**2 * y - GM_E / r_E**3 * y - GM_M / r_M**3 * y

    return np.array([vx, vy, ax, ay])


def RK4(f, t, h, u):
    k1 = f(t, u)
    k2 = f(t + h / 2, u + h * k1 / 2)
    k3 = f(t + h / 2, u + h * k2 / 2)
    k4 = f(t + h, u + h * k3)
    return u + h * (k1 + 2 * k2 + 2 * k3 + k4) / 6


def Adams4(f, t0, tn, h, u0):
    t = np.arange(t0, tn + h, h)
    u = np.zeros((len(t), len(u0)))
    u[0] = u0

    for i in range(1, 4):
        u[i] = RK4(f, t[i - 1], h, u[i - 1])

    for i in range(3, len(t) - 1):
        p = (
            u[i]
            + h
            * (
                55 * f(t[i], u[i])
                - 59 * f(t[i - 1], u[i - 1])
                + 37 * f(t[i - 2], u[i - 2])
                - 9 * f(t[i - 3], u[i - 3])
            )
            / 24
        )

        u[i + 1] = (
            u[i]
            + h
            * (
                9 * f(t[i + 1], p)
                + 19 * f(t[i], u[i])
                - 5 * f(t[i - 1], u[i - 1])
                + f(t[i - 2], u[i - 2])
            )
            / 24
        )

        x_pos = u[i, 0]
        y_pos = u[i, 1]
        r = (x_pos - R_EM) ** 2 + y_pos**2

        if np.sqrt(r) <= r_corr and x_pos > 0:
            str = "Спутник попал в указанный диапазон"
            return t[:i], u[:i], str
    str = "Спутник не попал в указанный диапазон"
    return t, u, str


psi = np.linspace(0, 2 * np.pi, 1000)
x_corr = r_corr * np.cos(psi) + R_EM
y_corr = r_corr * np.sin(psi)
x_noo = r0 * np.cos(psi)
y_noo = r0 * np.sin(psi)


good = []
count = 0
h = 100
initial_angles = np.linspace(5 * np.pi / 4, 3 * np.pi / 2, 200)
for angle in initial_angles:
    x0 = r0 * np.cos(angle)
    y0 = r0 * np.sin(angle)
    delta_v = 0.32
    vx0 = -v0_nhoo * np.sin(angle) * (1 + delta_v)
    vy0 = v0_nhoo * np.cos(angle) * (1 + delta_v)

    u0 = [x0, y0, vx0, vy0]

    time, sol, str = Adams4(equations, 0, T, h, u0)
    if str == "Спутник попал в указанный диапазон" and count < 3:
        good.append((sol[:, 0], sol[:, 1], angle))
        count += 1
        if count == 3:
            break

for x, y, th in good:
    plt.figure(1)
    plt.plot(x, y, label=rf"Траектория с начальным углом $\phi$ = {th}")
    plt.plot(x[0], y[0], "o")
    plt.plot(x[-1], y[-1], "o")

    plt.figure(2)
    plt.subplot(1, 2, 1)
    plt.plot(x, y, label=rf"Траектория с начальным углом $\phi$ = {th}")
    plt.plot(x[0], y[0], "o")
    plt.plot(x[-1], y[-1], "o")

    plt.subplot(1, 2, 2)
    plt.plot(x, y, label=rf"Траектория с начальным углом $\phi$ = {th}")
    plt.plot(x[0], y[0], "o")
    plt.plot(x[-1], y[-1], "o")


plt.figure(1)
plt.scatter(0, 0, color="blue", label="Earth")
plt.scatter(R_EM, 0, color="grey", label="Moon")
plt.plot(x_corr, y_corr, ls="--")
plt.plot(x_noo, y_noo, ls="--")
plt.title("Траектория орбиты (В системе Земля)")
plt.legend()
plt.grid()
plt.axis("equal")

# plt.savefig('До Луны' ,dpi = 300)

plt.figure(2)
plt.subplot(1, 2, 1)
plt.scatter(0, 0, color="blue", label="Earth")
plt.scatter(R_EM, 0, color="grey", label="Moon")
plt.plot(x_corr, y_corr, ls="--")
plt.plot(x_noo, y_noo, ls="--")
plt.axis("equal")
plt.xlim(-3368 - 200, -3368 + 200)
plt.ylim(-6000 - 200, -6000 + 200)
plt.title("Окрестность Земли")
plt.grid(True, alpha=0.3)

plt.subplot(1, 2, 2)
plt.scatter(0, 0, color="blue", label="Earth")
plt.scatter(R_EM, 0, color="grey", label="Moon")
plt.plot(x_corr, y_corr, ls="--")
plt.plot(x_noo, y_noo, ls="--")
plt.axis("equal")
plt.xlim(R_EM + (-5 * r_corr), R_EM + 5 * r_corr)
plt.ylim(-1.5 * r_corr, 1.5 * r_corr)
plt.title("Окрестность Луны")
plt.grid()

# plt.savefig('Окрестности' ,dpi = 300)


# Для тестирования конкретных орбит
plt.figure(3)
angle = 4.18293892734
x0 = r0 * np.cos(angle)
y0 = r0 * np.sin(angle)
delta_v = 0.32
vx0 = -v0_nhoo * np.sin(angle) * (1 + delta_v)
vy0 = v0_nhoo * np.cos(angle) * (1 + delta_v)

u0 = [x0, y0, vx0, vy0]

time, sol, str = Adams4(equations, 0, T, h, u0)

plt.plot(sol[:, 0], sol[:, 1], label=rf"Траектория с начальным углом $\phi$ = {angle}")
plt.scatter(0, 0, color="blue", label="Earth")
plt.scatter(R_EM, 0, color="grey", label="Moon")
plt.plot(x_corr, y_corr, ls="--")
plt.plot(x_noo, y_noo, ls="--")
plt.plot()
plt.axis("equal")
plt.title("Траектория орбиты (В системе Земля)")
plt.legend()
plt.grid()

plt.show()

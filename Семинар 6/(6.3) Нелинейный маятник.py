import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import solve_ivp


def f(t, u):
    return np.array([u[1], np.sin(2 * t) - 2 * u[1] - 9 * u[0]])


def Eyler(f, t0, t_end, h, u0):
    t = np.arange(t0, t_end + h, h)
    u = np.zeros([len(t), len(u0)])
    u[0] = u0
    for i in range(1, len(t)):
        u[i] = u[i - 1] + h * f(t[i - 1], u[i - 1])
    return t, u


def RK2(f, t0, t_end, h, u0):
    t = np.arange(t0, t_end + h, h)
    u = np.zeros([len(t), len(u0)])
    u[0] = u0
    for i in range(1, len(t)):
        k1 = h * f(t[i - 1], u[i - 1])
        k2 = h * f(t[i - 1] + h / 2, u[i - 1] + k1 / 2)
        u[i] = u[i - 1] + k2
    return t, u


t0 = 0
t_end = 10
h = 0.01
u0 = [1, 1]

time, u = Eyler(f, t0, t_end, h, u0)
time_rk, u_rk = RK2(f, t0, t_end, h, u0)
res = solve_ivp(f, [t0, t_end], u0, max_step=h)

x_eyler, v_eyler = u[:, 0], u[:, 1]
x_rk, v_rk = u_rk[:, 0], u_rk[:, 1]
x_ivp, v_ivp = res.y[0, :], res.y[1, :]

plt.figure(1)
plt.plot(time, x_eyler, label="Eyler")
plt.plot(time_rk, x_rk, label="RK2", ls="--")
plt.plot(res.t, x_ivp, label="solve_ivp")
plt.legend()
plt.xlabel("Время t")
plt.ylabel("x(t)")
plt.grid()

plt.figure(2)
plt.plot(time, v_eyler, label="Eyler")
plt.plot(time_rk, v_rk, label="RK2", ls="--")
plt.plot(res.t, v_ivp, label="solve_ivp")
plt.legend()
plt.xlabel("Время t")
plt.ylabel("x'(t) = v(t)")
plt.grid()

plt.figure(3)
plt.plot(x_eyler, v_eyler, label="Eyler")
plt.plot(x_rk, v_rk, label="RK2", ls="--", lw=3)
plt.plot(x_ivp, v_ivp, label="solve_ivp")
plt.legend()
plt.xlabel("x(t)")
plt.ylabel("x'(t) = v(t)")
plt.grid()

plt.figure(4)

E_eyler = 1 / 2 * v_eyler**2 + 9 / 2 * x_eyler**2
E_rk = 1 / 2 * v_rk**2 + 9 / 2 * x_rk**2
E_ivp = 1 / 2 * v_ivp**2 + 9 / 2 * x_ivp**2

# plt.plot(time, E_eyler, label = 'Eyler')
plt.plot(time_rk, 1 / 2 * v_rk**2, label="RK2")
plt.plot(time_rk, 9 / 2 * x_rk**2, label="RK2")
plt.plot(time_rk, E_rk, label="RK2")
# plt.plot(res.t, E_ivp, label = 'solve_ivp')
plt.legend()
plt.xlabel("Время t")
plt.ylabel("Энергия E(t)")
plt.grid()


plt.show()

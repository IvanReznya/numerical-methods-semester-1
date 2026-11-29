import matplotlib.pyplot as plt
import numpy as np

a = 5
b = 1 / 4


def f(t, y):
    x, dx_dt = y
    return np.array([dx_dt, -(1 + a * np.sin(b * t) ** 2) * x])


def adaptiveRK4(f, t0, t1, y0, tol):
    hmin = tol  # choose tol as smallest time step
    ierr = 0  # error flag: 0 - abs(hmax)>hmin, 1 - abs(hmax)<hmin
    t = t0  # initialize initial time t
    tnew = t1  # initialize terminal time t+h
    h = t1 - t0  # initialize time step h (can be negative!)
    y = y0  # initialize initial point
    tout = [t]
    yout = [y]
    n = 0

    while t != t1:  # when t reaches t1, stop
        y1 = Predictor_corrector(f, t, h, y)  # calculate y_h(t+h)
        y12 = Predictor_corrector(f, t, h / 2, y)  # calculate y_{h/2}(t+h/2)
        y2 = Predictor_corrector(f, t + h / 2, h / 2, y12)  # calculate y_{h/2}(t+h)
        err = 4 / 3 * np.linalg.norm(y2 - y1, np.inf)  # estimate eps_h
        rela = max((err / tol) ** (1 / 3), 1.0e-16)  # eliminate division by zero
        hmax = h / rela  # in calculating hmax
        n += 1

        if rela > 2:  # if abs(h/2) > abs(hmax), time step is too large,
            h = 2 * hmax  # reduce time step for next try
            tnew = t + h  # reduce time interval for next try
        else:  # abs(h/2) <= abs(hmax), time step is okay,
            y = y2  # accept y_{h/2}(t+h) as next initial point
            tout.append(t)  # store initial time
            yout.append(y)  # store initial point

            t = tnew  # shift next initial time
            tnew = t + h  # shift next terminal time

            if abs(tnew - t0) > abs(t1 - t0):  # if terminal time overstepped t1
                tnew = t1  # adjust next terminal time
                h = tnew - t  # adjust next time step

    tout = np.array(tout)  # write result in same format as ode45
    yout = np.array(yout)  # write result in same format as ode45
    return tout, yout, ierr, n


def Predictor_corrector(f, t, h, y):
    p = y + h * f(t, y)
    return y + h / 2 * (f(t, y) + f(t + h, p))


tol = 1e-3
t0 = 0
tend = 10
y0 = [0, 1]


t, res, ierr, N = adaptiveRK4(f, t0, tend, y0, tol)


plt.plot(res[:, 0], res[:, 1], label=f"adaptiveRK4, N = {N}")
plt.scatter(res[:, 0][0], res[:, 1][0], color="red")
plt.axis("equal")
plt.grid()
plt.legend()
plt.show()

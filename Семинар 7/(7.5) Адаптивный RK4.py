import matplotlib.pyplot as plt
import numpy as np


def adaptiveRK4(f, t0, t1, y0, tol):
    hmin = tol  # choose tol as smallest time step
    ierr = 0  # error flag: 0 - abs(hmax)>hmin, 1 - abs(hmax)<hmin
    t = t0  # initialize initial time t
    tnew = t1  # initialize terminal time t+h
    h = t1 - t0  # initialize time step h (can be negative!)
    y = y0  # initialize initial point
    tout = [t]
    yout = [y]

    while t != t1:  # when t reaches t1, stop
        y1 = RK4(f, t, h, y)  # calculate y_h(t+h)
        y12 = RK4(f, t, h / 2, y)  # calculate y_{h/2}(t+h/2)
        y2 = RK4(f, t + h / 2, h / 2, y12)  # calculate y_{h/2}(t+h)
        err = 16 * np.linalg.norm(y2 - y1, np.inf) / 15  # estimate eps_h
        rela = max((err / tol) ** 0.2, 1.0e-16)  # eliminate division by zero
        hmax = h / rela  # in calculating hmax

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
    return tout, yout, ierr


def RK4(f, t, h, y):
    k1 = f(t, y)
    k2 = f(t + h / 2, y + h * k1 / 2)
    k3 = f(t + h / 2, y + h * k2 / 2)
    k4 = f(t + h, y + h * k3)
    res = y + h * (k1 / 6 + k2 / 3 + k3 / 3 + k4 / 6)
    return res


tol = 1.0e-16
tinit = 0
tend = 10
yinit = np.array([1, 0])


def f(t, y):
    f = np.zeros(2)
    f[0] = y[1]
    f[1] = -y[0]
    return f


t, res, ierr = adaptiveRK4(f, tinit, tend, yinit, tol)
print(res)
plt.plot(res[:, 0], res[:, 1])
plt.show()

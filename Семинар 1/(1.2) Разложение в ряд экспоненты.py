import matplotlib.pyplot as plt
import numpy as np


def exp_series(x):

    eps = 1e-16
    res = 1
    a = x
    k = 1
    N = 0
    N_max = 100
    while abs(a) > eps and N < N_max:
        res += a
        k += 1
        a *= x / k
        N += 1
    return res


X = np.arange(-20, 40, 0.01)
exp_vals = [exp_series(x) for x in X]
exp_vals_ = [1 / e for e in exp_vals]


plt.plot(X, exp_vals)
plt.plot(X, exp_vals_)
plt.axvline(x=0, color="black")
plt.axhline(y=0, color="black")
# plt.plot(X, np.exp(X))
# plt.plot(X, np.exp(-X))
plt.xlabel("X")
plt.ylabel("$e^x$")
plt.ylim(-2, 5)
plt.xlim(-20, 10)
plt.grid()
plt.show()

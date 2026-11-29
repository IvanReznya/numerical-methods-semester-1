import numpy as np


def mash_eps(dtype):
    eps = dtype(1)
    while 1 + dtype(eps) > 1:
        eps_prev = eps
        eps = dtype(eps / 2)
    print("Type", dtype, "mash_eps = ", eps_prev)


mash_eps(np.float16)
mash_eps(np.float32)
mash_eps(np.float64)
mash_eps(int)

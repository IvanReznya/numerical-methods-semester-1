from numpy.polynomial.legendre import leggauss

a = 0
b = 3
N = 4


def f(x):
    return 8 * x**7 - 2 * x**3 + 1


def Gauss_L(f, a, b, N):
    nodes, weight = leggauss(N)
    nodes_correct = [
        (a + b) * 0.5 + (b - a) * 0.5 * nodes[i] for i in range(len(nodes))
    ]
    res = 0
    for i in range(N):
        res += f(nodes_correct[i]) * weight[i]
    return (b - a) * 0.5 * res


print(Gauss_L(f, a, b, N))

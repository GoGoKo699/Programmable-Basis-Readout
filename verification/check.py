"""Compare exact program coupling to a tridiagonal spin model."""
from math import factorial, sqrt, erfc, exp, pi
import numpy as np
from sympy import S
from sympy.physics.wigner import clebsch_gordan as cg


def profile(n, ell):
    if ell > n:
        return 0.
    return factorial(n)**2/(factorial(n-ell)*factorial(n+ell+1))


def gram(n, twice_J, twice_j):
    J, j = S(twice_J)/2, S(twice_j)/2
    k = list(range(-min(twice_J, twice_j), min(twice_J, twice_j)+1, 2))
    M = np.array([[float(cg(n/ S(2), n/ S(2), l, n/ S(2), -n/ S(2), 0) *
                         cg(l, j, J, 0, S(h)/2, S(h)/2)) for h in k] for l in range(n+1)])
    u = np.array(k)/2
    a = u[:-1]
    J, j = float(J), float(j)
    off = np.sqrt((J-a)*(J+a+1)*(j-a)*(j+a+1))
    A = np.diag(J*(J+1)+j*(j+1)-2*u*u)+np.diag(off, 1)+np.diag(off, -1)
    z, V = np.linalg.eigh(A)
    ell = np.rint((np.sqrt(1+4*np.maximum(0, z))-1)/2).astype(int)
    B = (V * [(2*J+1)*profile(n, int(l)) for l in ell]) @ V.T
    sign = (-1.)**np.arange(len(k))
    assert np.allclose(M.T @ M, sign[:, None]*B*sign)
    if J+j <= n:
        inv = np.linalg.inv(B)
        rate = 1/abs(inv).sum(axis=1)
        assert np.linalg.eigvalsh(B-np.diag(rate))[0] > -1e-10
        return rate


for n in [1, 3, 6]:
    for m in [1, 2, 3, 4]:
        for J2 in range(m % 2, 2*n+m+1, 2):
            gram(n, J2, m)
assert np.allclose(gram(1, 1, 1), 1/3)
assert gram(1, 3, 1) is None
# Test the low-spin rows that a cutoff at J=j would discard.
assert gram(3, 0, 2)[0] > 0
assert gram(3, 2, 4).size == 3
print("Clebsch-Gordan and tridiagonal Gram matrices agree, including singular sectors")
c = .5
print("m/sqrt(n) -> 1, limiting success", round(exp(-c*c)-sqrt(pi)*c*erfc(c), 8))

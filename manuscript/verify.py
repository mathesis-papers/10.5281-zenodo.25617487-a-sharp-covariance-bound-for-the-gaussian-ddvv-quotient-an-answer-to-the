"""Exact checks for the commutator coefficient and the spectral deficit."""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product


def basis(n, beta):
    # Sparse components (row, column, quaternion unit) before normalization.
    for i in range(n):
        yield {(i, i, 0): 1}
    for i, j in combinations(range(n), 2):
        for u in range(beta):
            yield {(i, j, u): 1, (j, i, u): 1 if u == 0 else -1}


def energy(x, y):
    z = {}
    for a, b, sign in [(x, y, 1), (y, x, -1)]:
        for (i, j, u), s in a.items():
            for (k, l, v), t in b.items():
                if j == k:
                    positive = not u or not v or (u, v) in [(1, 2), (2, 3), (3, 1)]
                    key = (i, l, u ^ v)
                    z[key] = z.get(key, 0) + sign*s*t*(1 if positive else -1)
    return F(sum(c*c for c in z.values()), len(x)*len(y))


pairs = cases = 0
for beta, n in product((1, 2, 4), range(1, 7)):
    units = list(basis(n, beta))
    d = len(units)
    total = sum(energy(x, y) for x, y in product(units, repeat=2))
    if d != n + beta*n*(n-1)//2 or total != beta*n*(d-1):
        raise ArithmeticError((beta, n, total))
    pairs += d*d
    print(beta, n, d, total, total/(d*d))
    for k in range(1, 6):
        bound = total*(k-1)/(d*(k*d+2))
        for spectrum in combinations_with_replacement(range(1, 5), k):
            for t in [0, F(1, 3), 1, 4]:
                a = [F(x)/(1+2*t*x) for x in spectrum]
                denom = d*d*sum(a)**2 + 2*d*sum(x*x for x in a)
                num = total*sum(x*y for i, x in enumerate(a)
                                for j, y in enumerate(a) if i != j)
                spread = sum((x-y)**2 for x, y in combinations(a, 2))
                gap = total*(d+2)*spread/(k*d+2)
                if bound*denom-num != gap or (gap == 0) != (n == 1 or len(set(spectrum)) == 1):
                    raise ArithmeticError((beta, n, spectrum, t))
                cases += 1
print(pairs, "ordered basis pairs")
print(cases, "spectral identities")

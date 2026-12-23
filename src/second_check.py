import sys
from fractions import Fraction


def inverse(M):
    n = len(M)
    A = [[Fraction(x) for x in r] + [Fraction(int(i == j)) for j in range(n)] for i, r in enumerate(M)]
    for c in range(n):
        piv = next(r for r in range(c, n) if A[r][c] != 0)
        A[c], A[piv] = A[piv], A[c]
        d = A[c][c]
        A[c] = [x / d for x in A[c]]
        for r in range(n):
            if r != c and A[r][c] != 0:
                g = A[r][c]
                A[r] = [x - g * y for x, y in zip(A[r], A[c])]
    return [r[n:] for r in A]


path = sys.argv[1]
n, k = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (35, 25)
symbol = {"0": 0, "1": 1, "-1": -1}
W = [[symbol[tok] for tok in line.split()] for line in open(path).read().strip().split("\n")]
assert len(W) == n and all(len(r) == n for r in W)
V = inverse(W)
ok = all(V[j][i] * k == W[i][j] for i in range(n) for j in range(n))
print(("SECOND CHECK PASSED: W^-1 = W^T/%d exactly" if ok else "SECOND CHECK FAILED for weight %d") % k)
sys.exit(0 if ok else 1)

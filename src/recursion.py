import sys

import numpy as np

from family import Field, build


def paley(F):
    q = F.q
    C = np.zeros((q + 1, q + 1), int)
    C[0, 1:] = 1
    C[1:, 0] = 1
    C[1:, 1:] = [[F.chi[F.sub(y, x)] for y in range(q)] for x in range(q)]
    return C


def lift(W, k):
    W = np.array(W)
    W = W * np.where(W[:, :1] < 0, -1, 1)
    D, R = W[W[:, 0] == 1, 1:], W[W[:, 0] == 0, 1:]
    F = Field(k)
    top = [np.concatenate([[1], D[a]] + [D[F.add[b][F.mul[a][c]]] for c in range(k)]) for a in range(k) for b in range(k)]
    low = np.kron(paley(F), R)
    return np.vstack([top, np.hstack([np.zeros((len(low), 1), int), low])])


if __name__ == "__main__":
    q = int(sys.argv[1]); k = q * q
    M = lift(build(q), k)
    n = len(M)
    G = M.astype(np.float64) @ M.T.astype(np.float64)
    assert M.shape == (n, n) and set(np.unique(M)) <= {-1, 0, 1} and (G == k * k * np.eye(n)).all()
    print(f"W({n},{k * k}) from W({q * q + 2 * q},{k}): PASSED")

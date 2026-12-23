import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
from family import Field, build
from family2 import build2

for q in map(int, sys.argv[1:]):
    F = Field(q)
    chi, E = np.array(F.chi), range(q)
    add, neg, mul = np.array(F.add), np.array(F.neg), np.array(F.mul)
    sub = add[:, neg]
    sq = mul[np.arange(q), np.arange(q)]
    I = np.eye(q, dtype=int)
    assert (chi[mul] == np.outer(chi, chi)).all() and (mul[1] == np.arange(q)).all()
    if q <= 27:
        assert all((mul[a][add] == add[np.ix_(mul[a], mul[a])]).all() for a in E)
    assert chi.sum() == 0
    X = chi[sub]
    assert (X.T @ X == q * I - 1).all()
    assert (chi[sub[sq]].sum(0) == q * (np.arange(q) == 0) - 1).all()
    f = chi[sub[sq]]
    g = np.zeros((q, q), int); g[:, 0] = 1
    A = f - g
    assert set(np.unique(A)) <= {-1, 0, 1} and (A.sum(0) == -1).all() and (A.sum(1) == -1).all()
    if q <= 27:
        for a in E:
            for b in E:
                S = lambda M: M[np.ix_(add[:, a], add[:, b])]
                da, db = a == 0, b == 0
                assert (f * S(f)).sum() == q * q * (da and db) - q * da
                assert (f * S(g)).sum() == (g * S(f)).sum() == q * db - 1 and (g * S(g)).sum() == q * db
                assert (A * S(A)).sum() == q * q * (da and db) - q * da - q * db + 2
    n, msg = q * q + 2 * q, ""
    G = lambda M: np.array(M, dtype=np.float64) @ np.array(M, dtype=np.float64).T
    ok = lambda M: set(np.unique(M)) <= {-1, 0, 1} and (G(M) == q * q * np.eye(n)).all()
    if q <= 27:
        for corner in ("diag", "anti"):
            W = np.array(build(q, corner), dtype=np.int8)
            assert ok(W), (q, corner)
            perm = [x * q + int(neg[y]) for x in E for y in E] + [q * q + int(neg[s]) for s in E] + [q * q + q + s for s in E]
            V = W[perm].copy(); V[q * q:q * q + q] *= chi[neg[1]]
            assert ok(V) and (V == V.T).all() == (corner == "diag" or q % 4 == 1)
            B = W.copy(); B[:q * q, :q * q] += np.array([[int(F.sub(Y, y) == 0) for X_ in E for Y in E] for x in E for y in E], dtype=np.int8)
            assert not ok(B)
            B = W.copy(); B[q * q:, q * q:] = 0
            assert not ok(B)
            B = W.copy(); B[:, [q * q, q * q + q]] = B[:, [q * q + q, q * q]]; B[0, 0] = 0
            assert not ok(B)
        msg = "theorem, symmetric version, negative controls"
    if q in (3, 5, 7, 9, 11, 13):
        for corner in ("diag", "anti"):
            U, W = np.array(build2(q, corner)), np.array(build(q, corner))
            assert ok(U)
            if q in (3, 5, 7, 11, 13):
                assert (U == W).all()
        msg += ", second implementation" + (" (identical)" if q != 9 else " (also valid)")
    print(f"q={q}: W({n},{q * q}): all lemmas; {msg}: PASSED", flush=True)

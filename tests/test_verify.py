import os
import random
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from verify import failures


def conference6():
    chi = [0, 1, -1, -1, 1]
    return [[0] + [1] * 5] + [[1] + [chi[(j - i) % 5] for j in range(5)] for i in range(5)]


def kron(A, B):
    return [[a * b for a in ra for b in rb] for ra in A for rb in B]


def projective_circulant_13_9():
    from itertools import combinations
    for zeros in combinations(range(13), 4):
        support = [i for i in range(13) if i not in zeros]
        for mask in range(512):
            row = [0] * 13
            for b, i in enumerate(support):
                row[i] = 1 if mask >> b & 1 else -1
            if all(sum(row[i] * row[(i + s) % 13] for i in range(13)) == 0 for s in range(1, 7)):
                return [[row[(j - i) % 13] for j in range(13)] for i in range(13)]


def main():
    random.seed(0)
    C6 = conference6()
    good = [(C6, 6, 5), (kron(C6, C6), 36, 25), (projective_circulant_13_9(), 13, 9)]
    for W, n, k in good:
        assert failures(W, n, k) == [], (n, k)
        for _ in range(60):
            i, j = random.randrange(n), random.randrange(n)
            V = [r[:] for r in W]
            V[i][j] = random.choice([x for x in (-1, 0, 1) if x != V[i][j]])
            assert failures(V, n, k), "corruption missed"
        V = [r[:] for r in W]
        V[0] = V[1][:]
        assert failures(V, n, k)
        V = [r[:] for r in W]
        V[0][0] += 2
        assert failures(V, n, k)
        assert failures(W[:-1], n, k) and failures(W, n, k - 1)
    print("test_verify: all passed (3 true matrices accepted, 192 corrupted ones rejected)")


if __name__ == "__main__":
    main()

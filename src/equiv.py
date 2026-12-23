import io
import sys
import tarfile

import igraph
import numpy as np

from verify import read_matrix


def graph(W):
    n, m = W.shape
    E = [(2 * i, 2 * i + 1) for i in range(n + m)]
    for r, c in zip(*np.nonzero(W)):
        f = int(W[r, c] < 0)
        E += [(2 * int(r), 2 * (n + int(c)) + f), (2 * int(r) + 1, 2 * (n + int(c)) + 1 - f)]
    return igraph.Graph(2 * (n + m), E), [0] * (2 * n) + [1] * (2 * m)


def equivalence(U, V):
    (g, cg), (h, ch) = graph(U), graph(V)
    if U.shape != V.shape or g.ecount() != h.ecount():
        return None
    if g.count_automorphisms(color=cg) != h.count_automorphisms(color=ch):
        return None
    found = g.isomorphic_bliss(h, color1=cg, color2=ch, return_mapping_12=True)
    same, m = (found[0], found[1]) if isinstance(found, tuple) else (found, None)
    if not same:
        return None
    n = len(U)
    T = np.zeros_like(V)
    p = [m[2 * i] // 2 for i in range(2 * n)]
    s = [1 - 2 * (m[2 * i] % 2) for i in range(2 * n)]
    for i in range(n):
        for j in range(n):
            T[p[i], p[n + j] - n] = s[i] * s[n + j] * U[i, j]
    assert (T == V).all(), "library returned a wrong map"
    return p, s


def group_order(W):
    g, c = graph(W)
    return int(g.count_automorphisms(color=c))


if __name__ == "__main__":
    ours = {f: np.array(read_matrix(f)) for f in sys.argv[1:]}
    rng = np.random.default_rng(1)
    for f, W in ours.items():
        n = len(W)
        D = (W[rng.permutation(n)] * rng.choice([1, -1], n)[:, None])[:, rng.permutation(n)] * rng.choice([1, -1], n)
        B = D.copy(); B[0, np.nonzero(D[0])[0][0]] *= -1
        assert equivalence(D, W) and not equivalence(B, W)
        print(f, "signed automorphism group order", group_order(W), "| equivalent to own transpose:", bool(equivalence(W.T, W)))
    k = list(ours)
    for i in range(len(k)):
        for j in range(i):
            print(k[j], "~", k[i], ":", bool(equivalence(ours[k[j]], ours[k[i]])))
    if not sys.stdin.isatty():
        with tarfile.open(fileobj=io.BytesIO(sys.stdin.buffer.read()), mode="r:gz") as tar:
            for m in tar.getmembers():
                if not m.isfile() or m.size > 100000:
                    continue
                rows = []
                for line in tar.extractfile(m).read().decode("utf-8", "replace").splitlines():
                    try:
                        v = [int(x) for x in line.replace(",", " ").split()]
                    except ValueError:
                        continue
                    if len(v) == 35:
                        rows.append(v)
                if len(rows) != 35:
                    continue
                M = np.array(rows)
                for f, W in ours.items():
                    e, t = equivalence(W, M), equivalence(W.T, M)
                    if e or t:
                        print("EQUIVALENT (verified map):", f, "=", m.name.split("/")[-1], "| direct", bool(e), "| via transpose", bool(t), "| group", group_order(M))

def field(q):
    p = next(d for d in range(2, q + 1) if q % d == 0)
    if q == p:
        return list(range(p)), lambda a, b: (a + b) % p, lambda a, b: a * b % p, 0, 1
    assert q == p * p
    r = next(r for r in range(2, p) if pow(r, (p - 1) // 2, p) == p - 1)
    return ([(a, b) for b in range(p) for a in range(p)], lambda u, v: ((u[0] + v[0]) % p, (u[1] + v[1]) % p),
            lambda u, v: ((u[0] * v[0] + r * u[1] * v[1]) % p, (u[0] * v[1] + u[1] * v[0]) % p), (0, 0), (1, 0))


def build2(q, corner="diag"):
    F, add, mul, zero, one = field(q)

    def power(a, n):
        out = one
        for _ in range(n):
            out = mul(out, a)
        return out

    neg = {a: next(b for b in F if add(a, b) == zero) for a in F}
    chi = {a: 0 if a == zero else 1 if power(a, (q - 1) // 2) == one else -1 for a in F}
    A = {(x, y): -1 for x in F for y in F}
    for t in F:
        if t != zero:
            for x in F:
                A[x, add(mul(add(t, t), x), neg[mul(t, t)])] += 1
    names = [("G", x, y) for x in F for y in F] + [("P", s) for s in F] + [("R", s) for s in F]

    def entry(u, v):
        if u[0] == "G" and v[0] == "G":
            return A[add(v[1], neg[u[1]]), add(v[2], neg[u[2]])]
        if u[0] != "G" and v[0] != "G":
            return int((u[0] == v[0]) == (corner == "diag"))
        g, b = (u, v) if u[0] == "G" else (v, u)
        return chi[add(b[1], neg[g[2] if b[0] == "P" else g[1]])]

    return [[entry(u, v) for v in names] for u in names]

import sys

q = int(sys.argv[1])
found = set()


def rec(t, lines, cover):
    if t == q:
        found.add(tuple(lines))
        return
    for c in range(q):
        pts = [(x, (t * x + c) % q) for x in range(q)]
        if all(cover.get(p, 0) < 2 for p in pts):
            new = dict(cover)
            for p in pts:
                new[p] = new.get(p, 0) + 1
            rec(t + 1, lines + [c], new)


rec(1, [], {})
inv = lambda a: pow(a, -1, q)
par = set()
for a in range(1, q):
    for u in range(q):
        for v in range(q):
            par.add(tuple((-t * u + v - t * t * inv(4 * a)) % q for t in range(1, q)))
            par.add(tuple((v - t * (u - inv(t) ** 2 * inv(4 * a))) % q for t in range(1, q)))
print(f"q={q}: {len(found)} line sets, {len(par)} from parabolas, equal: {found == par}, expected 2(q-1)q^2 = {2*(q-1)*q*q}")
assert found == par and len(par) == 2 * (q - 1) * q * q

import sys


class Field:
    def __init__(self, q):
        p = next(d for d in range(2, q + 1) if q % d == 0)
        e, t = 0, 1
        while t < q:
            t, e = t * p, e + 1
        if t != q:
            raise ValueError(f"{q} is not a prime power")
        self.q, self.p, self.e = q, p, e
        self.digits = [[a // p ** i % p for i in range(e)] for a in range(q)]
        self.add = [[self._num([x + y for x, y in zip(self.digits[a], self.digits[b])]) for b in range(q)] for a in range(q)]
        self.neg = [self._num([-x for x in self.digits[a]]) for a in range(q)]
        for low in range(q):
            self.mod = self.digits[low]
            self.mul = [[self._mul(a, b) for b in range(q)] for a in range(q)]
            if all(self.mul[a][b] for a in range(1, q) for b in range(1, q)):
                break
        else:
            raise AssertionError("no irreducible polynomial found")
        squares = {self.mul[a][a] for a in range(1, q)}
        self.chi = [0] + [1 if a in squares else -1 for a in range(1, q)]

    def _num(self, v):
        return sum(x % self.p * self.p ** i for i, x in enumerate(v))

    def _mul(self, a, b):
        e, r = self.e, [0] * (2 * self.e)
        for i, x in enumerate(self.digits[a]):
            for j, y in enumerate(self.digits[b]):
                r[i + j] += x * y
        for d in range(2 * e - 1, e - 1, -1):
            for i in range(e):
                r[d - e + i] -= r[d] * self.mod[i]
        return self._num(r[:e])

    def sub(self, a, b):
        return self.add[a][self.neg[b]]


def build(q, corner="diag"):
    if q % 2 == 0:
        raise ValueError("q must be odd")
    F = Field(q)
    chi, sub, mul, E = F.chi, F.sub, F.mul, range(q)
    pts = [(x, y) for x in E for y in E]
    W = []
    for x, y in pts:
        row = []
        for X, Y in pts:
            a, b = sub(X, x), sub(Y, y)
            row.append(chi[sub(mul[a][a], b)] - (b == 0))
        W.append(row + [chi[sub(s, y)] for s in E] + [chi[sub(s, x)] for s in E])
    one, zero = [1] * q, [0] * q
    pp, pr = (one, zero) if corner == "diag" else (zero, one)
    W += [[chi[sub(s, y)] for x, y in pts] + pp + pr for s in E]
    W += [[chi[sub(s, x)] for x, y in pts] + pr + pp for s in E]
    return W


if __name__ == "__main__":
    M = build(int(sys.argv[1]), sys.argv[2])
    with open(sys.argv[3], "w", encoding="ascii", newline="\n") as fh:
        fh.write("\n".join(" ".join(map(str, r)) for r in M) + "\n")

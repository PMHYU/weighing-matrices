import hashlib
import sys


def read_matrix(path):
    with open(path, encoding="ascii") as fh:
        return [[int(x) for x in line.split()] for line in fh if line.strip()]


def failures(W, n, k):
    if len(W) != n or any(len(r) != n for r in W):
        return [f"shape is not {n}x{n}"]
    bad = []
    if any(x not in (-1, 0, 1) for r in W for x in r):
        bad.append("an entry is outside {0,1,-1}")
    cols = [list(c) for c in zip(*W)]
    for name, lines in (("row", W), ("column", cols)):
        for i in range(n):
            if sum(1 for x in lines[i] if x != 0) != k:
                bad.append(f"{name} {i} does not have {k} nonzeros")
            for j in range(i, n):
                want = k if i == j else 0
                got = sum(a * b for a, b in zip(lines[i], lines[j]))
                if got != want:
                    bad.append(f"{name}s {i},{j}: inner product {got}, want {want}")
    return bad


def digest(W):
    return hashlib.sha256("\n".join(" ".join(map(str, r)) for r in W).encode()).hexdigest()


def main(argv):
    if len(argv) not in (2, 4):
        print("usage: python src/verify.py FILE [n k]")
        return 2
    n, k = (int(argv[2]), int(argv[3])) if len(argv) == 4 else (35, 25)
    W = read_matrix(argv[1])
    bad = failures(W, n, k)
    if bad:
        print(f"NOT a W({n},{k}): {len(bad)} problem(s); first: {bad[0]}")
        return 1
    print(f"VERIFIED: this is a W({n},{k}).  sha256 = {digest(W)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

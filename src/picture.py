from family import build

BLUE, RED, GRAY, INK, MUTED = "#2a78d6", "#e34948", "#efefef", "#1f1f1f", "#666666"
COLOR = {1: BLUE, 0: GRAY, -1: RED}
FONT = 'font-family="Segoe UI, Arial, sans-serif"'


def legend(x, y, labels):
    out = []
    for v, t in zip((1, 0, -1), labels):
        out.append(f'<rect x="{x}" y="{y - 11}" width="13" height="13" fill="{COLOR[v]}"/>')
        out.append(f'<text x="{x + 19}" y="{y}" font-size="13" fill="{INK}">{t}</text>')
        x += 34 + 7.2 * len(t)
    return out


def matrix(q, path, c=9):
    W, n = build(q), q * q + 2 * q
    X, Y, S = 50, 84, n * c
    o = [f'<text x="{X}" y="28" font-size="18" font-weight="600" fill="{INK}">W({n},{q*q})</text>',
         f'<text x="{X}" y="48" font-size="13" fill="{MUTED}">{n} rows; any two are orthogonal; each has {q*q} nonzero entries</text>']
    o += legend(X, 72, ("+1", "0", "\u22121"))
    for i, r in enumerate(W):
        for j, v in enumerate(r):
            o.append(f'<rect x="{X + j*c}" y="{Y + i*c}" width="{c - .6}" height="{c - .6}" fill="{COLOR[v]}"/>')
    for k in (q * q, q * q + q):
        o.append(f'<path d="M{X + k*c - .3} {Y}V{Y + S}M{X} {Y + k*c - .3}H{X + S}" stroke="{INK}" stroke-width="1.5"/>')
    for name, a, b in (("points", 0, q * q), ("P", q * q, q * q + q), ("R", q * q + q, n)):
        m = (a + b) / 2 * c
        o.append(f'<text x="{X + m}" y="{Y + S + 18}" font-size="13" text-anchor="middle" fill="{MUTED}">{name}</text>')
        o.append(f'<text x="{X - 8}" y="{Y + m + 4}" font-size="13" text-anchor="end" fill="{MUTED}">{name}</text>')
    save(path, X + S + 20, Y + S + 32, o)


def parabola(q, path, c=52):
    X, Y, S = 40, 96, q * c
    sq = {a * a % q for a in range(1, q)}
    o = [f'<text x="{X}" y="28" font-size="18" font-weight="600" fill="{INK}">Tangents of Y = X\u00b2 over {q} elements</text>',
         f'<text x="{X}" y="48" font-size="13" fill="{MUTED}">number = tangent lines through the point; ring = on the parabola</text>']
    o += legend(X, 76, ("2 tangents: +1", "1: 0", "0: \u22121"))
    for x in range(q):
        for y in range(q):
            d = (x * x - y) % q
            v = 0 if d == 0 else 1 if d in sq else -1
            px, py = X + x * c, Y + (q - 1 - y) * c
            o.append(f'<rect x="{px}" y="{py}" width="{c - 2}" height="{c - 2}" fill="{COLOR[v]}"/>')
            if d == 0:
                o.append(f'<circle cx="{px + c/2 - 1}" cy="{py + c/2 - 1}" r="16" fill="none" stroke="{INK}" stroke-width="2"/>')
            o.append(f'<text x="{px + c/2 - 1}" y="{py + c/2 + 4}" font-size="15" text-anchor="middle" fill="{INK if v == 0 else "#ffffff"}">{v + 1}</text>')
    for t in range(q):
        o.append(f'<text x="{X + t*c + c/2 - 1}" y="{Y + S + 16}" font-size="13" text-anchor="middle" fill="{MUTED}">{t}</text>')
        o.append(f'<text x="{X - 10}" y="{Y + (q - 1 - t)*c + c/2 + 4}" font-size="13" text-anchor="end" fill="{MUTED}">{t}</text>')
    save(path, X + S + 20, Y + S + 30, o)


def save(path, w, h, parts):
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" {FONT}>'
                 f'<rect width="{w}" height="{h}" fill="#ffffff"/>\n' + "\n".join(parts) + "\n</svg>\n")


if __name__ == "__main__":
    matrix(7, "W63_49_diag.svg")
    parabola(7, "parabola_q7.svg")

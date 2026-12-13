"""Closed-interval clearance with rational time. No frame sampling."""

from fractions import Fraction as F
from itertools import combinations

from .hardware import Hardware, Point
from .physical import Op, Violation

Segment = tuple[Point, Point, int, int]


def minimum(a: Segment, b: Segment, lo: int, hi: int) -> tuple[F, F]:
    """Return squared distance and a minimizing absolute time on [lo,hi]."""
    p, q, s, d = a
    x, y, t, e = b
    u = [F(j - i, d) for i, j in zip(p, q)]
    w = [F(j - i, e) for i, j in zip(x, y)]
    r = [i - j - v * s + z * t for i, j, v, z in zip(p, x, u, w)]
    v = [i - j for i, j in zip(u, w)]
    speed = sum(i * i for i in v)
    when = F(lo) if not speed else max(F(lo), min(F(hi), -sum(i * j for i, j in zip(r, v)) / speed))
    return sum((i + j * when) ** 2 for i, j in zip(r, v)), when


def obstructed(p: Point, q: Point, x: Point, r: int) -> bool:
    """Exact point-to-segment test, including both endpoints."""
    dx, dy = q[0] - p[0], q[1] - p[1]
    a, b = x[0] - p[0], x[1] - p[1]
    norm = dx * dx + dy * dy
    projection = dx * a + dy * b
    if projection <= 0:
        return a * a + b * b < r * r
    if projection >= norm:
        return (a - dx) ** 2 + (b - dy) ** 2 < r * r
    return (dx * b - dy * a) ** 2 < r * r * norm


def clearance(h: Hardware, held: dict, active: tuple[Op, ...], lo: int, hi: int) -> None:
    moves = [o for o in active if o.kind == "move"]

    def segment(o):
        return h.traps[o.src].xy, h.traps[o.dst].xy, o.start, o.duration

    def check(a, b, atoms, ops):
        d2, t = minimum(a, b, lo, hi)
        if d2 < h.clearance**2:
            raise Violation(
                "MIN_SEPARATION_VIOLATION",
                ops,
                f">= {h.clearance} nm",
                f"{float(d2) ** 0.5:.6g} nm at {t} ns, {a}, {b}",
                repair="split",
                atoms=atoms,
                interval=(lo, hi),
            )

    for a, b in combinations(moves, 2):
        check(segment(a), segment(b), a.atoms + b.atoms, [a, b])
    for o in moves:
        a = segment(o)
        for atom, k in held.items():
            x = h.traps[k].xy
            if obstructed(a[0], a[1], x, h.clearance):
                check(a, (x, x, 0, 1), o.atoms + (atom,), [o])

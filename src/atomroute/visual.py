"""Portable schedule drawings, without a plotting backend."""

from html import escape

from .hardware import Hardware
from .physical import Schedule


def drawing(h: Hardware, s: Schedule) -> str:
    xs, ys = zip(*(t.xy for t in h.traps.values()))

    def xy(k):
        x, y = h.traps[k].xy
        return (
            80 + 640 * (x - min(xs)) / max(1, max(xs) - min(xs)),
            290 - 210 * (y - min(ys)) / max(1, max(ys) - min(ys)),
        )

    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 360" font-family="sans-serif" fill="#173042"><rect width="800" height="360" fill="#f5f8fa"/>'
    ]
    for z in h.zones:
        coords = [xy(k) for k, t in h.traps.items() if t.zone == z]
        if not coords:
            continue
        xx, yy = zip(*coords)
        parts.append(
            f'<rect x="{min(xx) - 50}" y="{min(yy) - 42}" width="{max(xx) - min(xx) + 100}" height="{max(yy) - min(yy) + 84}" fill="#dfeaf0" rx="10"/><text x="{min(xx) - 44}" y="{min(yy) - 48}">{escape(z)} · {h.zones[z].kind}</text>'
        )
    pos = list(s.initial)
    for o in sorted(s.ops, key=lambda o: o.start):
        if o.kind not in ("cz", "move"):
            continue
        if o.kind == "move":
            a, b = o.src, o.dst
            pos[o.atoms[0]] = b
            color = "#247f88"
        else:
            a, b = [pos[i] for i in o.atoms]
            color = "#b14c31"
        x, y = xy(a)
        u, v = xy(b)
        parts.append(
            f'<path d="M{x} {y}L{u} {v}" stroke="{color}" stroke-width="3" stroke-dasharray="6 3"><title>{escape(o.id)} at {o.start} ns</title></path>'
        )
    for k, t in h.traps.items():
        x, y = xy(k)
        label = escape(k) + (" · read" if h.permits(k, "measure") else "")
        atom = f"a{s.initial.index(k)}" if k in s.initial else ""
        parts.append(
            f'<circle cx="{x}" cy="{y}" r="14" fill="#173042"/><text x="{x}" y="{y + 5}" fill="white" text-anchor="middle">{atom}</text><text x="{x}" y="{y + 34}" text-anchor="middle">{label}</text>'
        )
    return "".join(parts) + "</svg>"


def timeline(s: Schedule) -> str:
    height = 90 + 44 * len(s.initial)
    first = min((o.start for o in s.ops), default=0)
    scale = 800 / max(1, s.span)
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 {height}" font-family="sans-serif" font-size="12"><rect width="100%" height="100%" fill="#f5f8fa"/><text x="20" y="24">{escape(s.method)} · {s.span} ns</text>'
    ]
    for i in range(len(s.initial)):
        parts.append(f'<text x="20" y="{64 + 44 * i}">a{i}</text>')
    for o in s.ops:
        x = 72 + (o.start - first) * scale
        width = o.duration * scale
        color = {
            "move": "#237b80",
            "cz": "#a54629",
            "measure": "#68519c",
            "wait": "#657381",
            "load": "#815813",
            "unload": "#815813",
        }.get(o.kind, "#244365")
        for a in o.atoms:
            y = 44 + 44 * a
            parts.append(
                f'<rect x="{x}" y="{y}" width="{width}" height="32" rx="3" fill="{color}" stroke="white"><title>{escape(o.id)} [{o.start}, {o.end})</title></rect>'
            )
            if width > 7 * len(o.kind):
                parts.append(
                    f'<text x="{x + width / 2}" y="{y + 20}" text-anchor="middle" fill="white">{o.kind}</text>'
                )
    for i in range(6):
        parts.append(
            f'<text x="{72 + i * 160}" y="{height - 14}" text-anchor="middle">{first + s.span * i / 5:g}</text>'
        )
    return "".join(parts) + "</svg>"

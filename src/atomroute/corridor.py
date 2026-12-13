"""Post-evaluation study. Each atom leaves its row vertically before crossing."""

from .hardware import Edge, Hardware, Trap, Zone, travel, zoned


def corridor(n: int) -> Hardware:
    base = zoned(n, 2, 2)
    traps = base.traps.copy()
    for k, t in base.traps.items():
        traps["v" + k] = Trap(
            xy=(t.xy[0], 3000 if k.startswith("s") else 7000), zone="via", kind="buffer"
        )
    edges = []

    def connect(a, b):
        d2 = sum((x - y) ** 2 for x, y in zip(traps[a].xy, traps[b].xy))
        for src, dst in [(a, b), (b, a)]:
            edges.append(Edge(src=src, dst=dst, duration=travel(d2, base.speed)))

    for k in base.traps:
        connect(k, "v" + k)
    for e in base.edges:
        if e.src.startswith("s"):
            connect("v" + e.src, "v" + e.dst)
    return Hardware(
        **{
            **base.model_dump(),
            "name": f"corridor-{n}",
            "traps": traps,
            "zones": {**base.zones, "via": Zone(kind="buffer", capacity=n, gates=())},
            "edges": tuple(edges),
        }
    )

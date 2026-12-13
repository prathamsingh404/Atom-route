"""Synthetic profile builders. Portability never mutates either approved input."""

from .frontend import Circuit
from .hardware import Edge, Hardware, Trap, Zone, travel, zoned
from .physical import Schedule
from .validation import require, validate


def lanes(n: int = 2, shared: bool = True) -> Hardware:
    base = zoned(n, movers=2)
    traps = base.traps.copy()
    caps = {**base.capacity, "bus": 2}
    edges = []
    for j in range(2):
        mid = f"b{j}"
        end = f"i{j:03}"
        x = base.traps[end].xy[0]
        traps[mid] = Trap(zone="via", kind="buffer", xy=(x, 5000))
        lane = "lane:main" if shared else f"lane:{j}"
        caps[lane] = 1
        for k in [*base.storage(), end]:
            dx = traps[k].xy[0] - x
            for a, b in [(k, mid), (mid, k)]:
                edges.append(
                    Edge(
                        src=a,
                        dst=b,
                        duration=travel(dx * dx + 5000**2, base.speed),
                        controls=(lane, "bus"),
                    )
                )
    return Hardware(
        **{
            **base.model_dump(),
            "name": f"lanes-{n}-{shared}",
            "model": "lane",
            "traps": traps,
            "zones": {**base.zones, "via": Zone(kind="buffer", capacity=2, gates=())},
            "edges": tuple(edges),
            "capacity": caps,
        }
    )


def geometric(n: int = 2) -> Hardware:
    base = zoned(n, movers=2)
    edges = tuple(
        Edge(src=a, dst=b, duration=travel(base.d2(a, b), base.speed))
        for a in base.traps
        for b in base.traps
        if a != b
    )
    return Hardware(
        **{**base.model_dump(), "name": f"ideal-{n}", "model": "geometric", "edges": edges}
    )


def portability(source: Hardware, target: Hardware, c: Circuit, s: Schedule) -> dict:
    require(source, c, s)
    # Explicit counterfactual. Only the input binding changes, never the operations.
    trial = s.model_copy(update=dict(architecture=target.digest()))
    report = validate(target, c, trial)
    return dict(
        source=source.digest(),
        target=target.digest(),
        status="DIRECT" if report.status == "VALID" else "INCOMPATIBLE",
        report=report.model_dump(),
    )

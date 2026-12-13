"""Cost estimates from a replayed schedule. No calibrated noise channel."""

from collections import Counter
from math import exp, inf, isfinite, log, sqrt
from typing import Annotated

from pydantic import Field, NonNegativeFloat, PositiveFloat

from .core import Record
from .frontend import Circuit
from .hardware import Hardware
from .physical import Schedule
from .replay import sweep
from .validation import require

Probability = Annotated[float, Field(ge=0, le=1)]


class Cost(Record):
    local: Probability = 0.999
    cz: Probability = 0.99
    measure: Probability = 0.98
    transfer: Probability = 0.999
    loss_per_um: NonNegativeFloat = 0.0001
    coherence_ns: PositiveFloat = 100000
    spectator_per_ns: NonNegativeFloat = 0.0002


def penalty(p: float, count: int) -> float:
    if not count:
        return 0.0
    return -log(p) * count if p else inf


def metrics(h: Hardware, c: Circuit, s: Schedule, cost: Cost = Cost()) -> dict:
    require(h, c, s)
    moves = [o for o in s.ops if o.kind == "move"]
    paths = [0.0] * c.n
    travel = [0] * c.n
    counts = [0] * c.n
    use = Counter()
    classes = Counter(o.kind for o in s.ops)
    edges = {(e.src, e.dst): e for e in h.edges}
    for o in s.ops:
        if o.kind != "wait":
            use[o.kind] += o.duration
        if o.kind == "move":
            a = o.atoms[0]
            paths[a] += sqrt(h.d2(o.src, o.dst)) / 1000
            travel[a] += o.duration
            counts[a] += 1
            for r in edges[o.src, o.dst].controls:
                use[r] += o.duration
    peak = exposure = work = gate_time = 0
    start = min((o.start for o in s.ops), default=0)
    for t, end, held, active, _, _, _ in sweep(h, s):
        width = end - max(t, start)
        gates = [o for o in active if o.gate is not None and o.kind != "barrier"]
        interacting = {a for o in gates if o.kind == "cz" for a in o.atoms}
        zone = {a for a, k in held.items() if h.zones[h.traps[k].zone].kind == "interaction"}
        work += width * len(zone)
        if interacting:
            exposure += width * len(zone - interacting)
        gate_time += width * len(gates)
        peak = max(peak, len(gates))
    transfers = classes["load"] + classes["unload"]
    distance = sum(paths)
    span = s.span
    idle = c.n * span - sum(len(o.atoms) * o.duration for o in s.ops if o.kind != "wait")
    terms = dict(
        gate=penalty(cost.local, classes["rx"] + classes["rz"])
        + penalty(cost.cz, classes["cz"])
        + penalty(cost.measure, classes["measure"]),
        transfer=penalty(cost.transfer, transfers),
        survival=distance * cost.loss_per_um,
        coherence=idle / cost.coherence_ns,
        spectator=exposure * cost.spectator_per_ns,
    )
    total = sum(terms.values())
    capacity = sum(z.capacity for z in h.zones.values() if z.kind == "interaction")
    return dict(
        makespan_ns=span,
        moves=len(moves),
        movement_batches=len({o.start for o in moves}),
        transfers=transfers,
        distance_um=distance,
        mean_um=distance / c.n,
        max_um=max(paths),
        atom_um=paths,
        atom_motion_ns=travel,
        atom_moves=counts,
        zone_transitions=sum(h.traps[o.src].zone != h.traps[o.dst].zone for o in moves),
        buffer_visits=sum(h.zones[h.traps[o.dst].zone].kind == "buffer" for o in moves),
        idle_atom_ns=idle,
        cz_stages=len({o.start for o in s.ops if o.kind == "cz"}),
        gate_count=len(c.gates),
        peak_gates=peak,
        mean_gates=gate_time / max(span, 1),
        spectator_atom_ns=exposure,
        utilization={r: use[r] / (max(span, 1) * cap) for r, cap in h.capacity.items()},
        interaction_utilization=work / max(1, span * capacity),
        factors={k: exp(-v) for k, v in terms.items()},
        negative_log_score=total if isfinite(total) else None,
        synthetic_score=exp(-total),
    )

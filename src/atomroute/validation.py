"""Decision boundary. No imports from planners or optimizers."""

from collections import defaultdict
from itertools import combinations

from qiskit import QuantumCircuit
from qiskit.quantum_info import Operator

from .frontend import Circuit, Gate, reconstruct
from .geometry import clearance
from .hardware import Hardware
from .physical import Op, Report, Schedule, Violation
from .replay import frame, sweep


def _identity(h: Hardware, c: Circuit, s: Schedule) -> None:
    if h.digest() != s.architecture:
        raise Violation("ARCHITECTURE_HASH_MISMATCH", expected=h.digest(), observed=s.architecture)
    if c.digest() != s.circuit:
        raise Violation("CIRCUIT_HASH_MISMATCH", expected=c.digest(), observed=s.circuit)
    if sorted(s.mapping) != list(range(c.n)) or len(s.initial) != c.n:
        raise Violation("INVALID_MAPPING", observed=s.mapping)
    if not set(s.initial) <= set(h.storage()):
        raise Violation("UNKNOWN_TRAP", expected="available storage", observed=s.initial)
    for a, b in combinations(range(c.n), 2):
        if s.initial[a] == s.initial[b]:
            raise Violation("DUPLICATE_OCCUPANCY", atoms=(a, b))
        if h.d2(s.initial[a], s.initial[b]) < h.clearance**2:
            raise Violation(
                "MIN_SEPARATION_VIOLATION", atoms=(a, b), expected=h.clearance, observed="initial"
            )


def _logical(h: Hardware, c: Circuit, s: Schedule, o: Op, seen: set, done: set, held: dict) -> None:
    if o.gate is None or not 0 <= o.gate < len(c.gates):
        raise Violation("UNKNOWN_LOGICAL_GATE", [o])
    g = c.gates[o.gate]
    if g.id in seen:
        raise Violation("DUPLICATE_LOGICAL_GATE", [o])
    seen.add(g.id)
    for code, expected, observed in [
        ("GATE_TYPE", g.kind, o.kind),
        ("INCORRECT_OPERANDS", tuple(s.mapping[q] for q in g.qubits), o.atoms),
        ("INCORRECT_GATE_PARAMETER", g.params, o.params),
        ("MEASUREMENT_MAPPING_VIOLATION", g.bits, o.bits),
        ("DURATION", h.durations.get(o.kind), o.duration),
    ]:
        if expected != observed:
            raise Violation(code, [o], expected, observed)
    if not set(g.pred) <= done:
        raise Violation("DEPENDENCY_VIOLATION", [o], g.pred, sorted(done), repair="delay")
    sites = [held[a] for a in o.atoms]
    if not all(h.permits(k, o.kind) for k in sites):
        raise Violation("GATE_OUTSIDE_SUPPORTED_ZONE", [o], o.kind, sites)
    if o.kind == "cz" and h.d2(*sites) > h.interaction**2:
        raise Violation("INTERACTION_RANGE_VIOLATION", [o], h.interaction, h.d2(*sites) ** 0.5)


def _controls(h: Hardware, active: tuple, held: dict, edges: dict) -> dict:
    users = defaultdict(list)
    for o in active:
        if o.kind == "wait":
            continue
        users[o.kind].append(o)
        if o.kind == "move":
            for r in edges[o.src, o.dst].controls:
                users[r].append(o)
    for r, ops in users.items():
        if len(ops) > h.capacity[r]:
            raise Violation(
                "LANE_CAPACITY_EXCEEDED" if r.startswith("lane:") else "RESOURCE_OVERLAP",
                ops,
                h.capacity[r],
                len(ops),
                r,
                "split",
            )
    for o in users.get("cz", []):
        if users.get("move"):
            raise Violation("ILLUMINATION_DURING_MOVE", [o, *users["move"]], repair="delay")
        for a, k in held.items():
            if a not in o.atoms and any(h.d2(held[b], k) < h.spectator**2 for b in o.atoms):
                raise Violation(
                    "SPECTATOR_EXPOSURE_VIOLATION", [o], h.spectator, k, atoms=(*o.atoms, a)
                )
    return {r: [o.id for o in ops] for r, ops in users.items()}


def validate(h: Hardware, c: Circuit, s: Schedule, trace: bool = False) -> Report:
    events = []
    seen = set()
    edges = {(e.src, e.dst): e for e in h.edges if e.enabled}
    try:
        _identity(h, c, s)
        if h.model == "aod":
            from .aod import verify_beams

            verify_beams(h, s)
        for t, end, held, active, new, done, measured in sweep(h, s):
            for o in new:
                if o.kind in ("move", "wait", "load", "unload"):
                    if o.gate is not None or o.bits or o.params:
                        raise Violation("UNEXPECTED_PAYLOAD", [o])
                if o.kind != "move" and (o.src is not None or o.dst is not None):
                    raise Violation("UNEXPECTED_PATH", [o])
                if o.kind == "move":
                    e = edges.get((o.src, o.dst))
                    if not e or not h.traps[o.dst].available:
                        raise Violation(
                            "INVALID_TRANSPORT_EDGE",
                            [o],
                            "enabled path",
                            (o.src, o.dst),
                            repair="reroute",
                        )
                    if not all(h.zones[h.traps[k].zone].move for k in (o.src, o.dst)):
                        raise Violation("ILLEGAL_ZONE_TRANSITION", [o])
                    if h.d2(o.src, o.dst) > (o.duration * h.speed) ** 2:
                        raise Violation("TRANSPORT_SPEED_VIOLATION", [o], h.speed, o.duration)
                    if e.duration != o.duration:
                        raise Violation("DURATION", [o], e.duration, o.duration)
                elif o.kind in ("load", "unload"):
                    if h.model != "aod":
                        raise Violation("UNSUPPORTED_TRANSFER", [o])
                elif o.kind != "wait":
                    _logical(h, c, s, o, seen, done, held)
            resources = _controls(h, active, held, edges)
            clearance(h, held, active, t, end)
            if trace:
                events.append(dict(**frame(t, held, active, done, measured), resources=resources))
        if len(seen) != len(c.gates):
            raise Violation(
                "MISSING_LOGICAL_GATE",
                expected=sorted(set(range(len(c.gates))) - seen),
                observed="absent",
            )
    except Violation as exc:
        return Report(status="INVALID", profile=h.model, issues=(exc.issue,), events=events)
    return Report(status="VALID", profile=h.model, events=events)


def require(h: Hardware, c: Circuit, s: Schedule) -> Schedule:
    report = validate(h, c, s)
    if report.issues:
        raise ValueError(report.issues[0].model_dump_json())
    return s


def semantics(
    h: Hardware, c: Circuit, s: Schedule, original: QuantumCircuit, limit: int = 8
) -> str:
    """Compare scheduled operations in time order. Structural checks cover bits."""
    require(h, c, s)
    measured = sorted(
        (original.find_bit(i.qubits[0]).index, original.find_bit(i.clbits[0]).index)
        for i in original.data
        if i.operation.name == "measure"
    )
    if (
        original.num_qubits != c.n
        or original.num_clbits != c.bits
        or measured != sorted((g.qubits[0], g.bits[0]) for g in c.gates if g.kind == "measure")
    ):
        return "MISMATCH"
    if c.n > limit:
        return "STRUCTURAL"
    inv = {a: q for q, a in enumerate(s.mapping)}
    ordered = [
        Gate(
            id=o.gate,
            kind=o.kind,
            qubits=tuple(inv[a] for a in o.atoms),
            params=o.params,
            bits=o.bits,
            origin=o.gate,
        )
        for o in sorted(s.ops, key=lambda x: (x.start, x.id))
        if o.gate is not None
    ]

    def prefix(q):
        return Operator(q.remove_final_measurements(inplace=False))

    return (
        "NUMERICAL"
        if prefix(original).equiv(prefix(reconstruct(c, ordered)), atol=1e-9, rtol=1e-9)
        else "MISMATCH"
    )

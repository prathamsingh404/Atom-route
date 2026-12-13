"""Independent event sweep. Motion destinations are reserved until arrival."""

from collections import Counter, defaultdict

from .hardware import Hardware
from .physical import Op, Schedule, Violation


def sweep(h: Hardware, s: Schedule):
    held = dict(enumerate(s.initial))
    active = {}
    done = set()
    measured = set()
    starts = defaultdict(list)
    ends = defaultdict(list)
    ids = set()
    for o in s.ops:
        if o.id in ids or not o.id:
            raise Violation("DUPLICATE_ID", [o])
        ids.add(o.id)
        if not o.atoms or len(set(o.atoms)) != len(o.atoms) or not set(o.atoms) <= held.keys():
            raise Violation("UNKNOWN_ATOM", [o])
        if o.kind == "move" and (len(o.atoms) != 1 or o.dst not in h.traps or o.src not in h.traps):
            raise Violation("UNKNOWN_TRAP", [o])
        starts[o.start].append(o)
        ends[o.end].append(o)
    times = sorted({0, *starts, *ends})
    for i, t in enumerate(times):
        for o in ends[t]:
            del active[o.id]
            if o.kind == "move":
                held[o.atoms[0]] = o.dst
            if o.kind == "measure":
                measured.update(o.atoms)
            if o.gate is not None:
                done.add(o.gate)
        occupancy = {v: k for k, v in held.items()}
        if len(occupancy) != len(held):
            raise Violation("DUPLICATE_OCCUPANCY", observed=held, interval=(t, t))
        if not occupancy.keys() <= h.traps.keys():
            raise Violation("UNKNOWN_TRAP", observed=held)
        busy = {a: o for o in active.values() for a in o.atoms}
        reserved = {o.dst: o for o in active.values() if o.kind == "move"}
        new = sorted(starts[t], key=lambda x: x.id)
        for o in new:
            for a in o.atoms:
                if a in busy:
                    raise Violation("ATOM_OVERLAP", [busy[a], o], repair="delay")
                if a in measured and o.kind not in ("barrier", "wait"):
                    raise Violation("MEASURED_ATOM", [o])
                busy[a] = o
            if o.kind == "move":
                if held.get(o.atoms[0]) != o.src:
                    raise Violation("INVALID_SOURCE_OCCUPANCY", [o], held.get(o.atoms[0]), o.src)
                if o.dst in occupancy or o.dst in reserved:
                    raise Violation("OCCUPIED_DESTINATION", [o], "empty", o.dst, repair="reassign")
                reserved[o.dst] = o
            active[o.id] = o
        for o in new:
            if o.kind == "move":
                del held[o.atoms[0]]
        counts = Counter(h.traps[k].zone for k in [*held.values(), *reserved])
        for z, n in counts.items():
            if n > h.zones[z].capacity:
                raise Violation("ZONE_CAPACITY", new, h.zones[z].capacity, n, z)
        yield (
            t,
            times[i + 1] if i + 1 < len(times) else t,
            held.copy(),
            tuple(active.values()),
            new,
            done.copy(),
            measured.copy(),
        )


def frame(t: int, held: dict, active: tuple[Op, ...], done: set, measured: set) -> dict:
    return dict(
        ns=t,
        held={str(k): v for k, v in held.items()},
        active=sorted(o.id for o in active),
        completed=sorted(done),
        measured=sorted(measured),
    )

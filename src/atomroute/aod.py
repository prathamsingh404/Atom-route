"""Synchronous AOD batches only. Beam index pairs are (column,row)."""

from itertools import combinations, groupby

from .hardware import Hardware, zoned
from .physical import Op, Schedule, Violation


def coupled(n: int = 2) -> Hardware:
    base = zoned(n, movers=2)
    return Hardware(
        **{
            **base.model_dump(),
            "name": f"shared-row-{n}",
            "model": "aod",
            "beams": tuple((j, 0) for j in range(n)),
            "spacing": 1000,
            "transfer": 2,
            "capacity": {**base.capacity, "load": 2, "unload": 2},
        }
    )


def transfers(h: Hardware, ops: list[Op]) -> list[Op]:
    out = []
    now = 0
    for _, group in groupby(sorted(ops, key=lambda o: o.start), key=lambda o: o.start):
        block = list(group)
        if all(o.kind == "move" for o in block):
            # Independent proposals can have incompatible beam timing. Split those.
            groups = [block] if len({o.duration for o in block}) == 1 else [[o] for o in block]
            for moves in groups:
                for kind in ("load", "move", "unload"):
                    for o in moves:
                        out.append(
                            o.model_copy(update={"start": now})
                            if kind == "move"
                            else Op(
                                id=f"{kind}-{o.id}",
                                kind=kind,
                                atoms=o.atoms,
                                start=now,
                                duration=h.transfer,
                            )
                        )
                    now = out[-1].end
        else:
            out.extend(o.model_copy(update=dict(start=now)) for o in block)
            now += max(o.duration for o in block)
    return out


def verify_beams(h: Hardware, s: Schedule) -> None:
    if len(h.beams) < len(s.initial):
        raise Violation("AOD_CAPACITY")
    mobile = [o for o in s.ops if o.kind in ("load", "unload", "move")]
    used = set()
    for start, group in groupby(
        sorted((o for o in mobile if o.kind == "move"), key=lambda o: o.start),
        key=lambda o: o.start,
    ):
        moves = list(group)
        if len({m.end for m in moves}) != 1:
            raise Violation("AOD_ASYNCHRONOUS", moves, repair="split")
        end = moves[0].end
        for m in moves:
            if len(m.atoms) != 1 or m.atoms[0] not in range(len(s.initial)):
                raise Violation("UNKNOWN_ATOM", [m])
            if m.src not in h.traps or m.dst not in h.traps:
                raise Violation("UNKNOWN_TRAP", [m])
            for kind, t in [("load", start - h.transfer), ("unload", end)]:
                hits = [
                    o
                    for o in mobile
                    if o.kind == kind
                    and o.atoms == m.atoms
                    and o.start == t
                    and o.duration == h.transfer
                ]
                if len(hits) != 1:
                    raise Violation(
                        "TRANSFER_ALIGNMENT_VIOLATION",
                        [m],
                        f"{kind} at {t}",
                        len(hits),
                        repair="restore",
                    )
                used.add(hits[0].id)
        ids = {m.id for m in moves}
        for o in s.ops:
            if o.end <= start - h.transfer or o.start >= end + h.transfer:
                continue
            if o.id not in used | ids:
                raise Violation("AOD_ASYNCHRONOUS", [*moves, o], repair="split")
        for a, b in combinations(moves, 2):
            for axis, name in enumerate(("COLUMN", "ROW")):
                delta = h.beams[b.atoms[0]][axis] - h.beams[a.atoms[0]][axis]
                for x, y in [(a.src, b.src), (a.dst, b.dst)]:
                    gap = h.traps[y].xy[axis] - h.traps[x].xy[axis]
                    if delta == 0 and gap != 0:
                        raise Violation("AOD_SHARED_AXIS_VIOLATION", [a, b], 0, gap, name, "split")
                    if delta and gap * (1 if delta > 0 else -1) < h.spacing:
                        raise Violation(
                            f"AOD_{name}_ORDER_VIOLATION", [a, b], h.spacing, gap, name, "split"
                        )
    if any(o.kind != "move" and o.id not in used for o in mobile):
        raise Violation("ORPHAN_TRANSFER")

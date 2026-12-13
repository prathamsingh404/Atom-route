"""Batch adjacent transport intervals using conservative reservations."""

from collections import Counter

from .geometry import minimum
from .hardware import Hardware
from .physical import Op


def batch(h: Hardware, ops: list[Op]) -> list[Op]:
    edges = {(e.src, e.dst): e for e in h.edges}
    result = []
    pending = []
    resources = Counter()
    now = 0

    def compatible(o):
        if len(pending) >= h.capacity["move"]:
            return False
        if any(resources[r] >= h.capacity[r] for r in edges[o.src, o.dst].controls):
            return False

        def segment(m):
            return h.traps[m.src].xy, h.traps[m.dst].xy, 0, m.duration

        for other in pending:
            if set(o.atoms) & set(other.atoms) or {o.src, o.dst} & {other.src, other.dst}:
                return False
            d2, _ = minimum(segment(o), segment(other), 0, min(o.duration, other.duration))
            if d2 < h.clearance**2:
                return False
            # Unequal durations introduce a stationary tail.
            short, long = sorted((o, other), key=lambda m: m.duration)
            p = h.traps[short.dst].xy
            if (
                minimum((p, p, 0, 1), segment(long), short.duration, long.duration)[0]
                < h.clearance**2
            ):
                return False
        return True

    def flush():
        nonlocal now
        if pending:
            result.extend(o.model_copy(update={"start": now}) for o in pending)
            now += max(o.duration for o in pending)
            pending.clear()
            resources.clear()

    i = 0
    while i < len(ops):
        o = ops[i]
        if o.kind == "move":
            if not compatible(o):
                flush()
            pending.append(o)
            resources.update(edges[o.src, o.dst].controls)
            i += 1
        else:
            flush()
            end = now
            while i < len(ops) and ops[i].start == o.start:
                result.append(ops[i].model_copy(update={"start": now}))
                end = max(end, now + ops[i].duration)
                i += 1
            now = end
    flush()
    return result

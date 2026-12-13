"""Bounded proposals from first-fault diagnostics. No logical synthesis."""

from math import sqrt
from time import perf_counter

from .frontend import Circuit
from .hardware import Hardware
from .physical import Op, Schedule
from .routing import NoRoute, graph, route
from .validation import validate


def _proposals(h, s, issue, window):
    ids = set(issue.operations)
    focus = [o for o in s.ops if o.id in ids]
    if not focus:
        return
    edges = {(e.src, e.dst): e for e in h.edges if e.enabled}
    for o in reversed(focus):

        def patch(replacements, delay=0):
            ops = []
            for item in s.ops:
                if item.id == o.id:
                    ops.extend(replacements)
                elif item.start >= o.end:
                    ops.append(item.model_copy(update=dict(start=item.start + delay)))
                else:
                    ops.append(item)
            return s.model_copy(update=dict(ops=tuple(ops), method="repair"))

        for delay in sorted(
            {x.end - o.start for x in focus if x != o and 0 < x.end - o.start <= window}
        ):
            yield "split", patch([o.model_copy(update=dict(start=o.start + delay))], delay)
        if o.kind != "move" or o.src not in h.traps:
            continue
        if h.model == "aod":
            for kind, t in [("load", o.start - h.transfer), ("unload", o.end)]:
                if t >= 0:
                    extra = Op(
                        id=f"restore-{kind}-{o.id}",
                        kind=kind,
                        atoms=o.atoms,
                        start=t,
                        duration=h.transfer,
                    )
                    yield "restore", patch([o, extra])
        for k in sorted(h.traps):
            if (o.src, k) not in edges:
                continue
            e = edges[o.src, k]
            yield (
                "reassign",
                patch(
                    [o.model_copy(update=dict(dst=k, duration=e.duration))],
                    max(0, e.duration - o.duration),
                ),
            )
        if o.dst not in h.traps:
            continue
        g = graph(h)
        if g.has_edge(o.src, o.dst):
            g.remove_edge(o.src, o.dst)
        try:
            path = route(h, g, o.src, o.dst, set())
        except NoRoute:
            continue
        parts = []
        now = o.start
        for e in path:
            parts.append(
                o.model_copy(
                    update=dict(
                        id=f"{o.id}-{len(parts)}",
                        src=e.src,
                        dst=e.dst,
                        start=now,
                        duration=e.duration,
                    )
                )
            )
            now += e.duration
        if parts:
            yield "reroute", patch(parts, max(0, now - o.end))
    if len(focus) == 2 and all(o.kind == "move" for o in focus):
        a, b = focus
        if (a.src, b.dst) in edges and (b.src, a.dst) in edges:

            def swap(x, dst):
                return x.model_copy(update=dict(dst=dst, duration=edges[x.src, dst].duration))

            yield (
                "exchange destinations",
                s.model_copy(
                    update=dict(
                        method="repair",
                        ops=tuple(
                            swap(a, b.dst) if x == a else swap(b, a.dst) if x == b else x
                            for x in s.ops
                        ),
                    )
                ),
            )


def repair(
    h: Hardware,
    c: Circuit,
    s: Schedule,
    policy: str = "first",
    attempts: int = 32,
    window: int = 100,
    seconds: float = 5,
) -> tuple[Schedule | None, dict]:
    if policy not in ("first", "makespan", "movement"):
        raise ValueError("unknown repair policy")
    start = perf_counter()
    before = validate(h, c, s)
    if before.status == "VALID":
        return s, dict(status="UNCHANGED", attempts=0)
    tried = []
    best = None
    score = float("inf")

    def distance(candidate):
        moves = [o for o in candidate.ops if o.kind == "move"]
        if any(o.src not in h.traps or o.dst not in h.traps for o in moves):
            return None
        return sum(sqrt(h.d2(o.src, o.dst)) for o in moves)

    issue = before.issues[0]
    for kind, trial in _proposals(h, s, issue, window):
        if len(tried) >= attempts or perf_counter() - start >= seconds:
            break
        if abs(trial.span - s.span) > window:
            continue
        report = validate(h, c, trial)
        tried.append(
            dict(strategy=kind, status=report.status, violations=[v.code for v in report.issues])
        )
        if report.status == "VALID":
            value = distance(trial) if policy == "movement" else trial.span
            if value < score:
                best, score = trial, value
            if policy == "first":
                break
    result = dict(
        status="REPAIRED" if best else "UNRESOLVED",
        initial=issue.model_dump(),
        attempts=len(tried),
        trials=tried,
        runtime_s=perf_counter() - start,
    )
    if best:
        result["added_ns"] = best.span - s.span
        original = distance(s)
        result["added_um"] = None if original is None else (distance(best) - original) / 1000
    return best, result

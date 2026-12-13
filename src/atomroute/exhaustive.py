"""Tiny exhaustive uniform-cost search. Generate even illegal actions and replay prefixes."""

from heapq import heappop, heappush
from itertools import count

from .frontend import Circuit
from .hardware import Hardware
from .physical import Op, Schedule
from .validation import validate


def enumerate_optimum(h: Hardware, c: Circuit, horizon: int = 100) -> int | None:
    if c.n > 3 or len(h.traps) > 7 or len(c.gates) > 16 or h.model != "discrete":
        raise ValueError("tiny reference only")
    home = tuple(h.storage()[: c.n])
    if len(home) != c.n:
        raise ValueError("insufficient storage")
    counter = count()
    todo = [(0, next(counter), home, 0, ())]
    visited = set()
    base = Schedule(
        architecture=h.digest(),
        circuit=c.digest(),
        mapping=tuple(range(c.n)),
        initial=home,
        method="enumeration",
        ops=(),
    )
    prefixes = [c.model_copy(update=dict(gates=c.gates[:j])) for j in range(len(c.gates) + 1)]
    while todo:
        time, _, pos, i, ops = heappop(todo)
        if (pos, i) in visited:
            continue
        visited.add((pos, i))
        if (
            i == len(c.gates)
            and pos == home
            and validate(h, c, base.model_copy(update={"ops": ops})).status == "VALID"
        ):
            return time
        choices = []
        if i < len(c.gates):
            gate = c.gates[i]
            choices.append(
                (
                    pos,
                    i + 1,
                    Op(
                        id=str(len(ops)),
                        kind=gate.kind,
                        duration=h.durations[gate.kind],
                        start=time,
                        atoms=gate.qubits,
                        gate=i,
                        params=gate.params,
                        bits=gate.bits,
                    ),
                )
            )
        for a, k in enumerate(pos):
            for edge in h.edges:
                if edge.src == k:
                    after = list(pos)
                    after[a] = edge.dst
                    choices.append(
                        (
                            tuple(after),
                            i,
                            Op(
                                id=str(len(ops)),
                                kind="move",
                                duration=edge.duration,
                                start=time,
                                atoms=(a,),
                                src=k,
                                dst=edge.dst,
                            ),
                        )
                    )
        for after, j, o in choices:
            if o.end > horizon or (after, j) in visited:
                continue
            trial = base.model_copy(update=dict(ops=ops + (o,), circuit=prefixes[j].digest()))
            if validate(h, prefixes[j], trial).status == "VALID":
                heappush(todo, (o.end, next(counter), after, j, trial.ops))
    return None

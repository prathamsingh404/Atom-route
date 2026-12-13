"""Deterministic serial baseline. Acceptance always goes through independent replay."""

from time import monotonic

from .frontend import Circuit, Gate
from .hardware import Hardware
from .physical import Op, Schedule
from .routing import NoRoute, graph, route, slots
from .validation import require


class Plan:
    def __init__(self, h: Hardware, c: Circuit, initial: tuple[str, ...], seconds: float):
        self.h = h
        self.c = c
        self.home = initial
        self.pos = list(initial)
        self.ops = []
        self.now = 0
        self.deadline = monotonic() + seconds
        self.graph = graph(h)
        self.slots = slots(h)
        if len(initial) != c.n:
            raise NoRoute("insufficient storage")

    def check(self):
        if monotonic() >= self.deadline:
            raise TimeoutError("planner budget exhausted")

    def move(self, a: int, dst: str):
        self.check()
        for e in route(self.h, self.graph, self.pos[a], dst, set(self.pos) - {self.pos[a]}):
            self.ops.append(
                Op(
                    id=f"m{len(self.ops)}",
                    kind="move",
                    start=self.now,
                    duration=e.duration,
                    atoms=(a,),
                    src=e.src,
                    dst=e.dst,
                )
            )
            self.pos[a] = e.dst
            self.now += e.duration

    def targets(self, g: Gate) -> list[tuple[str, ...]]:
        if g.kind == "cz":
            choices = self.slots
        else:
            here = tuple(self.pos[a] for a in g.qubits)
            if all(self.h.permits(k, g.kind) for k in here):
                return [here]
            choices = [(k,) for k in self.h.traps if self.h.permits(k, g.kind)]
        busy = set(self.pos) - {self.pos[a] for a in g.qubits}
        return sorted(
            (
                p
                for p in choices
                if busy.isdisjoint(p)
                and (
                    g.kind != "cz"
                    or all(self.h.d2(k, b) >= self.h.spectator**2 for k in p for b in busy)
                )
            ),
            key=lambda p: (sum(self.h.d2(self.pos[a], k) ** 0.5 for a, k in zip(g.qubits, p)), p),
        )

    def prepare(self, g: Gate):
        for targets in self.targets(g):
            pairs = list(zip(g.qubits, targets))
            for order in (pairs, pairs[::-1]):
                start, len0, pos = self.now, len(self.ops), self.pos.copy()
                try:
                    for a, k in order:
                        self.move(a, k)
                    return
                except NoRoute:
                    self.now, self.pos = start, pos
                    del self.ops[len0:]
        raise NoRoute(f"no accessible site for {g.kind} {g.id}")

    def emit(self, g: Gate):
        self.ops.append(
            Op(
                id=f"g{g.id}",
                kind=g.kind,
                atoms=g.qubits,
                params=g.params,
                bits=g.bits,
                start=self.now,
                duration=self.h.durations[g.kind],
                gate=g.id,
            )
        )

    def finish(self, method: str, seed: int = 0, **config) -> Schedule:
        if self.h.model == "aod":
            from .aod import transfers

            self.ops = transfers(self.h, self.ops)
        return require(
            self.h,
            self.c,
            Schedule(
                architecture=self.h.digest(),
                circuit=self.c.digest(),
                mapping=tuple(range(self.c.n)),
                initial=self.home,
                method=method,
                ops=tuple(self.ops),
                seed=seed,
                config=config,
            ),
        )


def baseline(h: Hardware, c: Circuit, seconds: float = 30) -> Schedule:
    p = Plan(h, c, tuple(h.storage()[: c.n]), seconds)
    for g in c.gates:
        p.check()
        p.prepare(g)
        p.emit(g)
        p.now += h.durations[g.kind]
        if g.kind == "cz":
            for a in g.qubits:
                p.move(a, p.home[a])
    return p.finish("baseline")

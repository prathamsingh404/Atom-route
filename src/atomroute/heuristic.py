"""Ready-front scheduling with deterministic ties and bounded retention."""

from collections import Counter, defaultdict
from itertools import combinations
from typing import Literal

import networkx as nx
from pydantic import NonNegativeInt

from .compiler import Plan
from .core import Record
from .frontend import Circuit, Gate
from .hardware import Hardware
from .parallel import batch
from .physical import Schedule
from .placement import placement
from .routing import NoRoute


class Options(Record):
    placement: Literal["sequential", "random", "interaction"] = "interaction"
    grouping: bool = True
    parallel: bool = True
    reuse: bool = True
    lookahead: NonNegativeInt = 2
    critical: bool = True
    cost: bool = True
    fixed_order: bool = False
    selection: Literal["greedy", "matching", "exact"] = "greedy"


def select(ready: list[Gate], mode: str) -> list[Gate]:
    """Logical conflicts only. Physical feasibility is tested during assignment."""
    graph = nx.Graph()
    graph.add_nodes_from(range(len(ready)))
    graph.add_edges_from(
        (i, j)
        for i, j in combinations(range(len(ready)), 2)
        if set(ready[i].qubits) & set(ready[j].qubits)
    )
    if mode == "exact":
        if len(ready) > 16:
            raise ValueError("exact subset limited to 16 gates")
        ids = set(max(nx.find_cliques(nx.complement(graph)), key=len, default=[]))
    elif mode == "matching":
        pairs = nx.Graph()
        for i, g in reversed(list(enumerate(ready))):
            if len(g.qubits) == 2:
                pairs.add_edge(*g.qubits, index=i, weight=len(ready) - i)
        ids = {pairs[a][b]["index"] for a, b in nx.max_weight_matching(pairs, maxcardinality=True)}
    else:
        ids = set()
    for i in range(len(ready)):
        if ids.isdisjoint(graph[i]):
            ids.add(i)
    return [g for i, g in enumerate(ready) if i in ids]


def heuristic(
    h: Hardware, c: Circuit, options: Options = Options(), seed: int = 0, seconds: float = 30
) -> Schedule:
    p = Plan(h, c, placement(h, c, options.placement, seed), seconds)
    successors = defaultdict(list)
    depth = {}
    need = {}
    for g in c.gates:
        need[g.id] = len(g.pred)
        for pred in g.pred:
            successors[pred].append(g.id)
    for g in reversed(c.gates):
        depth[g.id] = h.durations[g.kind] + max((depth[j] for j in successors[g.id]), default=0)
    ready = {i for i, d in need.items() if not d}
    retained = set()
    retained_count = 0
    finished = 0
    while ready:
        p.check()

        def priority(i):
            if options.fixed_order:
                return (i,)
            g = c.gates[i]
            access = 0
            if options.cost and g.kind == "cz":
                access = min(
                    (
                        sum(h.d2(p.pos[a], k) ** 0.5 for a, k in zip(g.qubits, pair))
                        for pair in p.slots
                    ),
                    default=0,
                )
            return (
                -len(retained.intersection(g.qubits)),
                -depth[i] if options.critical else 0,
                access,
                i,
            )

        front = [c.gates[i] for i in sorted(ready, key=priority)]
        first = front[0]
        # Keep a shared endpoint only for an immediately executable interaction.
        keep = retained.intersection(first.qubits) if first.kind == "cz" else set()
        for a in sorted(retained - keep):
            p.move(a, p.home[a])
        group = []
        use = Counter()
        for g in select(front, options.selection) if options.grouping else [first]:
            if use[g.kind] >= h.capacity[g.kind]:
                continue
            if group and (g.kind == "cz") != (first.kind == "cz"):
                continue
            try:
                p.prepare(g)
            except NoRoute:
                if group:
                    continue
                for a in sorted(keep):
                    p.move(a, p.home[a])
                keep.clear()
                p.prepare(g)
            group.append(g)
            use[g.kind] += 1
        if not group:
            raise NoRoute("empty physical group")
        retained_count += sum(p.pos[a] != p.home[a] for a in keep)
        for g in group:
            p.emit(g)
            ready.remove(g.id)
            finished += 1
            for j in successors[g.id]:
                need[j] -= 1
                if not need[j]:
                    ready.add(j)
        p.now += max(h.durations[g.kind] for g in group)
        participants = {a for g in group if g.kind == "cz" for a in g.qubits}
        retained = set()
        if options.reuse and options.lookahead:
            for j in sorted(ready)[: options.lookahead]:
                if c.gates[j].kind == "cz":
                    retained.update(participants.intersection(c.gates[j].qubits))
        for a in sorted(participants - retained):
            p.move(a, p.home[a])
    if finished != len(c.gates):
        raise NoRoute("dependency deadlock")
    if options.parallel:
        p.ops = batch(h, p.ops)
    return p.finish(
        "heuristic", seed, options=options.model_dump(), retention_attempts=retained_count
    )

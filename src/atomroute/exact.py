"""Serial discrete reference. Event-expanded unit flow with integral arrival labels."""

from collections import Counter, defaultdict, deque
from itertools import combinations
from math import ceil
from time import perf_counter

import ortools
from ortools.sat.python import cp_model

from .frontend import Circuit
from .geometry import obstructed
from .hardware import Hardware
from .physical import Op, Schedule
from .validation import require


def bounds(h: Hardware, c: Circuit) -> dict:
    ends = {}
    work = Counter()
    degree = Counter()
    for g in c.gates:
        ends[g.id] = max((ends[p] for p in g.pred), default=0) + h.durations[g.kind]
        work[g.kind] += h.durations[g.kind]
        if g.kind == "cz":
            degree.update(g.qubits)
    return dict(
        critical_ns=max(ends.values(), default=0),
        resource_ns=max((ceil(w / h.capacity[r]) for r, w in work.items()), default=0),
        cz_stages=max(degree.values(), default=0),
    )


def _arcs(h, c, pos, i, outgoing):
    consumed = {g.qubits[0] for g in c.gates[:i] if g.kind == "measure"}
    if i < len(c.gates):
        g = c.gates[i]
        sites = [pos[a] for a in g.qubits]
        legal = all(h.permits(k, g.kind) for k in sites)
        if g.kind == "cz":
            legal &= h.d2(*sites) <= h.interaction**2 and all(
                h.d2(x, y) >= h.spectator**2 for x in sites for y in set(pos) - set(sites)
            )
        if legal:
            yield (
                (pos, i + 1),
                Op(
                    id=f"g{i}",
                    kind=g.kind,
                    atoms=g.qubits,
                    start=0,
                    duration=h.durations[g.kind],
                    gate=i,
                    bits=g.bits,
                    params=g.params,
                ),
            )
    for a, k in enumerate(pos):
        if a in consumed:
            continue
        for e in outgoing[k]:
            if e.dst in pos:
                continue
            if any(
                obstructed(h.traps[k].xy, h.traps[e.dst].xy, h.traps[j].xy, h.clearance)
                for j in pos
                if j != k
            ):
                continue
            after = pos[:a] + (e.dst,) + pos[a + 1 :]
            if any(
                n > h.zones[z].capacity for z, n in Counter(h.traps[x].zone for x in after).items()
            ):
                continue
            yield (
                (after, i),
                Op(
                    id="move",
                    kind="move",
                    atoms=(a,),
                    src=k,
                    dst=e.dst,
                    start=0,
                    duration=e.duration,
                ),
            )


def solve(
    h: Hardware,
    c: Circuit,
    horizon: int = 100,
    seconds: float = 10,
    seed: int = 0,
    max_states: int = 4000,
) -> tuple[Schedule | None, dict]:
    then = perf_counter()
    if (
        h.model != "discrete"
        or c.n > 8
        or len(c.gates) > 50
        or not 0 <= horizon <= 10**9
        or seconds < 0
    ):
        raise ValueError("unsupported serial reference size, profile or budget")
    home = tuple(h.storage()[: c.n])
    if (
        len(home) != c.n
        or any(h.d2(a, b) < h.clearance**2 for a, b in combinations(home, 2))
        or any(n > h.zones[z].capacity for z, n in Counter(h.traps[k].zone for k in home).items())
    ):
        raise ValueError("invalid fixed initial placement")
    meta = dict(
        horizon_ns=horizon,
        time_limit_s=seconds,
        seed=seed,
        workers=1,
        version=ortools.__version__,
        qubits=c.n,
        gates=len(c.gates),
        bounds=bounds(h, c),
        scope="serial, fixed order, sequential storage, return home",
        max_states=max_states,
    )
    model = cp_model.CpModel()
    start = (home, 0)
    goal = (home, len(c.gates))
    times = {start: model.new_int_var(0, horizon, "start")}
    model.add(times[start] == 0)
    outs = defaultdict(list)
    ins = defaultdict(list)
    outgoing = defaultdict(list)
    for e in h.edges:
        if e.enabled and all(
            h.traps[k].available and h.zones[h.traps[k].zone].move for k in (e.src, e.dst)
        ):
            outgoing[e.src].append(e)

    def finish(status, **data):
        return dict(
            **meta,
            status=status,
            states=len(times),
            variables=len(model.proto.variables),
            constraints=len(model.proto.constraints),
            wall_s=perf_counter() - then,
            **data,
        )

    todo = deque([start])
    while todo:
        if len(times) > max_states or perf_counter() - then >= seconds:
            return None, finish("UNKNOWN", reason="construction budget")
        node = todo.popleft()
        if node == goal:
            continue
        for dest, op in _arcs(h, c, *node, outgoing):
            if dest not in times:
                times[dest] = model.new_int_var(0, horizon, "")
                todo.append(dest)
            chosen = model.new_bool_var("")
            model.add(times[dest] == times[node] + op.duration).only_enforce_if(chosen)
            outs[node].append((chosen, dest, op))
            ins[dest].append(chosen)
    if goal not in times:
        times[goal] = model.new_int_var(0, horizon, "goal")
    for node in times:
        outgoing_vars = [x for x, _, _ in outs[node]]
        model.add(sum(outgoing_vars) - sum(ins[node]) == int(node == start) - int(node == goal))
        model.add(sum(outgoing_vars) <= 1)
    # The same path length expressed directly in arc variables strengthens the LP.
    cost = sum(x * op.duration for rows in outs.values() for x, _, op in rows)
    model.add(times[goal] == cost)
    model.minimize(cost)
    solver = cp_model.CpSolver()
    solver.parameters.num_search_workers = 1
    solver.parameters.random_seed = seed
    solver.parameters.max_time_in_seconds = max(0.0, seconds - (perf_counter() - then))
    status = solver.status_name(solver.solve(model))
    stats = dict(solver_s=solver.wall_time, log=solver.response_stats())
    if status not in ("FEASIBLE", "OPTIMAL"):
        return None, finish(status, **stats)
    ops = []
    node = start
    while node != goal:
        _, dest, op = next(row for row in outs[node] if solver.value(row[0]))
        ops.append(op.model_copy(update=dict(start=solver.value(times[node]), id=f"e{len(ops)}")))
        node = dest
    s = Schedule(
        architecture=h.digest(),
        circuit=c.digest(),
        mapping=tuple(range(c.n)),
        initial=home,
        method="exact",
        seed=seed,
        config=meta,
        ops=tuple(ops),
    )
    require(h, c, s)
    upper = solver.value(times[goal])
    if s.span != upper:
        raise RuntimeError("extracted objective mismatch")
    lower = solver.best_objective_bound
    return s, finish(
        status,
        objective_ns=upper,
        lower_ns=lower,
        gap=(upper - lower) / upper if upper else 0.0,
        **stats,
    )

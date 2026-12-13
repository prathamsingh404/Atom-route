from time import perf_counter

from .frontend import Circuit
from .hardware import Hardware
from .heuristic import Options, heuristic
from .metrics import Cost, metrics
from .physical import Schedule


def pareto(rows: list[dict], keys: tuple[str, ...]) -> list[dict]:
    pool = [
        r for r in rows if r.get("status") == "VALID" and all(r.get(k) is not None for k in keys)
    ]
    if len({(r["architecture"], r["circuit"], r["cost"]) for r in pool}) > 1:
        raise ValueError("incompatible candidates")
    return [
        a
        for a in pool
        if not any(all(b[k] <= a[k] for k in keys) and any(b[k] < a[k] for k in keys) for b in pool)
    ]


def optimize(
    h: Hardware,
    c: Circuit,
    s: Schedule,
    objective: str = "makespan_ns",
    seconds: float = 10,
    seed: int = 0,
    cost: Cost = Cost(),
) -> tuple[Schedule, dict]:
    keys = ("makespan_ns", "distance_um", "negative_log_score", "transfers")
    if objective not in keys:
        raise ValueError("unknown objective")

    def row(trial):
        return dict(
            status="VALID",
            architecture=h.digest(),
            circuit=c.digest(),
            cost=cost.digest(),
            schedule=trial.digest(),
            **metrics(h, c, trial, cost),
        )

    then = perf_counter()
    rows = [row(s)]
    best = s

    def score(r):
        return r[objective] if r[objective] is not None else float("inf")

    incumbent = score(rows[0])
    for name in ("sequential", "interaction", "random"):
        for depth in (0, 1, 2, 4):
            budget = seconds - (perf_counter() - then)
            if budget <= 0:
                break
            try:
                trial = heuristic(h, c, Options(placement=name, lookahead=depth), seed, budget)
                r = row(trial)
                if score(r) < incumbent:
                    best, incumbent = trial, score(r)
                    r["decision"] = "improved"
                else:
                    r["decision"] = "no strict improvement"
            except (ValueError, TimeoutError) as exc:
                r = dict(status="REJECTED", reason=str(exc))
            rows.append(dict(placement=name, lookahead=depth, **r))
    return best, dict(
        objective=objective,
        candidates=rows,
        pareto=[r["schedule"] for r in pareto(rows, keys)],
        runtime_s=perf_counter() - then,
    )

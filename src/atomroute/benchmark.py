"""Predeclared comparisons. Preserve every attempt, including missing solutions."""

import gzip
import sys
from pathlib import Path
from time import perf_counter

from qiskit import qasm3

from .aod import coupled
from .compiler import baseline
from .core import canonical, save, sha
from .evidence import seal
from .exact import solve
from .frontend import load, lower
from .hardware import Hardware, zoned
from .heuristic import Options, heuristic
from .metrics import Cost, metrics
from .physical import Schedule
from .profiles import geometric, lanes, portability
from .qmap import external
from .repair import repair
from .validation import semantics, validate
from .workloads import FAMILIES, generate


def benchmark(root: Path, suite: str = "development", include_external: bool = False) -> dict:
    if suite not in ("development", "evaluation", "followup", "cached"):
        raise ValueError("unknown suite")
    root.mkdir(parents=True, exist_ok=False)
    rows = []

    def store(obj):
        digest = obj.digest()
        path = root / "objects" / (digest + ".json.gz")
        if not path.exists():
            path.parent.mkdir(exist_ok=True)
            path.write_bytes(
                gzip.compress(canonical(obj.model_dump(mode="json")).encode(), mtime=0)
            )
        return digest

    def run(
        study,
        name,
        n,
        h,
        method="heuristic",
        trial=0,
        seed=41,
        options=Options(),
        limit=15,
        source=None,
    ):
        row = dict(
            study=study,
            name=name,
            n=n,
            method=method,
            trial=trial,
            seed=seed,
            profile=h.model,
            architecture=store(h),
            options=options.model_dump(),
            budget_s=limit,
        )
        rows.append(row)
        schedule = None
        start = perf_counter()
        try:
            qc = load(source)[0] if source else generate(name, n, seed)
            t = perf_counter()
            c = lower(qc)
            row["frontend_s"] = perf_counter() - t
            row["circuit"] = store(c)
            text = Path(source).read_bytes() if source else qasm3.dumps(qc).encode()
            row["input"] = sha(text)
            (root / "objects" / (row["input"] + ".qasm")).write_bytes(text)
            t = perf_counter()
            if method == "baseline":
                schedule = baseline(h, c, limit)
            elif method == "exact":
                schedule, row["solver"] = solve(h, c, 200, limit, seed)
            else:
                schedule = heuristic(h, c, options, seed, limit)
            row["plan_s"] = perf_counter() - t
            if schedule is None:
                row["status"] = row["solver"]["status"]
            else:
                row["schedule"] = store(schedule)
                t = perf_counter()
                report = validate(h, c, schedule)
                row["validation_s"] = perf_counter() - t
                row["status"] = report.status
                if report.issues:
                    row["issues"] = report.model_dump()["issues"]
                else:
                    row["semantics"] = semantics(h, c, schedule, qc)
                    if row["semantics"] == "MISMATCH":
                        row["status"] = "INVALID"
                    else:
                        row["metrics"] = metrics(h, c, schedule)
        except Exception as err:
            row.update(
                status="TIMEOUT" if isinstance(err, TimeoutError) else "FAILED",
                error=f"{type(err).__name__}: {err}",
            )
        row["total_s"] = perf_counter() - start
        print(len(rows), study, name, n, method, row["status"], flush=True, file=sys.stderr)
        return schedule if row["status"] == "VALID" else None

    if suite in ("followup", "cached"):
        from .corridor import corridor

        for n in (64, 100):
            for name in ("pairs", "star"):
                for trial in range(3):
                    run(
                        "corridor" if suite == "followup" else "cached",
                        name,
                        n,
                        corridor(n),
                        trial=trial,
                    )
        if suite == "followup":
            run("extended", "chain", 4, zoned(4), "exact", limit=60)
    elif suite == "development":
        for name in ("ghz", "pairs", "chain"):
            for method in ("baseline", "heuristic"):
                run("development", name, 4, zoned(4, 2, 2), method)
    else:
        for name in FAMILIES:
            n = 5 if name == "increment" else 6
            for method in ("baseline", "heuristic", "no-reuse"):
                run(
                    "families",
                    name,
                    n,
                    zoned(n, 2, 2),
                    method,
                    options=Options(reuse=method != "no-reuse"),
                )
        for name in ("pairs", "star"):
            for n in (8, 16, 32, 64, 100):
                for trial in range(3):
                    run("scale", name, n, zoned(n, 2, 2), trial=trial)
        serial = Options(
            placement="sequential",
            parallel=False,
            grouping=False,
            critical=False,
            cost=False,
            lookahead=1,
        )
        for name, n in (("pairs", 2), ("chain", 3), ("chain", 4)):
            for method in ("baseline", "serial", "exact"):
                run("reference", name, n, zoned(n), method, options=serial, limit=5)
        run("budget", "pairs", 2, zoned(), "exact", limit=0)
        for change in [
            dict(),
            dict(placement="sequential"),
            dict(grouping=False),
            dict(parallel=False),
            dict(reuse=False),
            dict(lookahead=0),
            dict(lookahead=4),
            dict(critical=False),
            dict(cost=False),
        ]:
            run("ablate", "chain", 8, zoned(8, 2, 2), options=Options(**change))
        for seed in (11, 23, 47):
            run(
                "placement",
                "chain",
                8,
                zoned(8, 2, 2),
                options=Options(placement="random"),
                seed=seed,
            )
        for n in (2, 4):
            ideal = geometric(n)
            base = run("portability", "pairs", n, ideal)
            for target in (lanes(n), coupled(n)):
                run("portability", "pairs", n, target)
                if base:
                    rows[-1]["portability"] = portability(
                        ideal, target, lower(generate("pairs", n)), base
                    )
        h = coupled()
        for label, params in [
            ("default", {}),
            ("transfer", dict(transfer=5)),
            ("spacing", dict(spacing=4500)),
            ("cz", dict(durations={**h.durations, "cz": 10})),
        ]:
            arch = Hardware(**{**h.model_dump(), **params})
            s = run("timing", "pairs", 2, arch)
            rows[-1]["factor"] = label
            if s:
                rows[-1]["rescore"] = [
                    dict(
                        cost=cost.model_dump(),
                        score=metrics(arch, lower(generate("pairs", 2)), s, cost)[
                            "synthetic_score"
                        ],
                    )
                    for cost in (
                        Cost(),
                        Cost(transfer=0.95),
                        Cost(coherence_ns=500),
                        Cost(spectator_per_ns=0.01),
                    )
                ]
        for speed in (1000, 4000):
            for pairs in (1, 2):
                run("capacity", "pairs", 6, zoned(6, pairs, 2, speed))
        qc, c = load("examples/bell.qasm")
        for path in sorted(Path("examples/invalid_schedules").glob("*.json")):
            arch = Hardware.read(
                "architectures/synthetic/"
                + ("parallel" if path.stem == "crossing" else "bell")
                + ".json"
            )
            original = Schedule.read(path)
            fixed, stats = repair(arch, c, original, "makespan")
            start = perf_counter()
            fresh = baseline(arch, c)
            elapsed = perf_counter() - start
            rows.append(
                dict(
                    study="repair",
                    name=path.stem,
                    architecture=store(arch),
                    circuit=store(c),
                    original=store(original),
                    schedule=store(fixed) if fixed else None,
                    semantics=semantics(arch, c, fixed, qc) if fixed else None,
                    status=stats["status"],
                    repair=stats,
                    recompile_s=elapsed,
                    recompiled=store(fresh),
                    recompiled_ns=fresh.span,
                )
            )
        for path in sorted(Path("benchmarks/third_party/qmap").glob("*.qasm")):
            run("public", path.stem, 32, zoned(32, 2, 2), source=path)
            if include_external:
                for mode in ("aware", "agnostic"):
                    row = dict(study="external", method=mode, name=path.stem)
                    rows.append(row)
                    try:
                        result = external(path, mode)
                        save(root / f"{path.stem}-{mode}.json", result)
                        row.update(
                            status=result["imported"]["status"],
                            compile_s=result["compile_s"],
                            circuit=result["circuit"],
                        )
                    except Exception as exc:
                        row.update(status="TOOL_ERROR", error=str(exc))
    save(root / "rows.json", rows)
    return seal(
        root, suite=suite, external=include_external, attempts=len(rows), cost=Cost().model_dump()
    )

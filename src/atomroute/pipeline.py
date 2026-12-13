"""Generate a complete replayable bundle, even for solver limits."""

import json
from pathlib import Path
from time import perf_counter

from .compiler import baseline
from .core import save, sha
from .evidence import seal, verify
from .exact import solve
from .frontend import load
from .hardware import Hardware
from .heuristic import Options, heuristic
from .metrics import Cost, metrics
from .physical import Schedule
from .report import report_html
from .validation import semantics, validate
from .visual import drawing, timeline


def compile_run(
    path: Path,
    h: Hardware,
    out: Path,
    method: str = "heuristic",
    seed: int = 0,
    seconds: float = 15,
    horizon: int = 200,
    options: Options = Options(),
    cost: Cost = Cost(),
    candidate: Schedule | None = None,
    analysis: dict | None = None,
) -> dict:
    start = perf_counter()
    original = path.read_bytes()
    qc, c = load(path)
    front = perf_counter() - start
    out.mkdir(parents=True, exist_ok=False)
    (out / "input.qasm").write_bytes(original)
    h.write(out / "architecture.json")
    c.write(out / "circuit.json")
    cost.write(out / "cost.json")
    cfg = dict(
        method=method, seed=seed, seconds=seconds, horizon=horizon, options=options.model_dump()
    )
    save(out / "config.json", cfg)
    data = dict(
        source=sha(original),
        architecture=h.digest(),
        circuit=c.digest(),
        config=cfg,
        qubits=c.n,
        gates=len(c.gates),
        profile=h.model,
        frontend_s=front,
    )
    if analysis is not None:
        data["analysis"] = analysis
    t = perf_counter()
    try:
        if candidate is not None:
            s = candidate
        elif method == "baseline":
            s = baseline(h, c, seconds)
        elif method == "heuristic":
            s = heuristic(h, c, options, seed, seconds)
        elif method == "exact":
            s, info = solve(h, c, horizon, seconds, seed)
            data["solver"] = info
            save(out / "solver.json", info)
        else:
            raise ValueError("unknown method")
        if candidate is None:
            data["planning_s"] = perf_counter() - t
        else:
            data["controller_s"] = (analysis or {}).get("runtime_s")
        if s is None:
            data["status"] = data["solver"]["status"]
        else:
            s.write(out / "schedule.json")
            data["schedule"] = s.digest()
            t = perf_counter()
            report = validate(h, c, s, True)
            data["validation_s"] = perf_counter() - t
            report.write(out / "validation.json")
            data.update(
                status=report.status,
                issues=[issue.model_dump(mode="json") for issue in report.issues],
            )
            if report.status == "VALID":
                data["semantics"] = semantics(h, c, s, qc)
                if data["semantics"] == "MISMATCH":
                    data["status"] = "INVALID"
                else:
                    data.update(
                        metrics=metrics(h, c, s, cost),
                        initial=s.initial,
                        final=report.events[-1]["held"],
                    )
                    save(out / "metrics.json", data["metrics"])
                    (out / "layout.svg").write_bytes(drawing(h, s).encode())
                    (out / "timeline.svg").write_bytes(timeline(s).encode())
            (out / "report.html").write_bytes(
                report_html(
                    h, s, dict(**data, dependencies={str(g.id): g.pred for g in c.gates})
                ).encode()
            )
    except (ValueError, TimeoutError, KeyError) as exc:
        data.update(status="TIMEOUT" if isinstance(exc, TimeoutError) else "FAILED", error=str(exc))
    data["total_s"] = perf_counter() - start
    save(out / "report.json", data)
    seal(
        out,
        source=data["source"],
        circuit=c.digest(),
        architecture=h.digest(),
        schedule=data.get("schedule"),
        config=cfg,
        status=data["status"],
        solver_status=data.get("solver", {}).get("status"),
    )
    return data


def reproduce(root: Path, mode: str = "all", out: Path | None = None) -> dict:
    manifest = verify(root)
    path = root / "input.qasm"
    h = Hardware.read(root / "architecture.json")
    qc, c = load(path)
    cfg = json.loads((root / "config.json").read_bytes())
    cost = Cost.read(root / "cost.json")
    if (
        cfg != manifest["config"]
        or sha(path.read_bytes()) != manifest["source"]
        or h.digest() != manifest["architecture"]
        or c.digest() != manifest["circuit"]
        or c.model_dump(mode="json") != json.loads((root / "circuit.json").read_bytes())
    ):
        raise ValueError("input or frontend drift")
    if mode == "recompile":
        if cfg["method"] not in ("baseline", "heuristic", "exact"):
            raise ValueError("use replay for a repaired or optimized schedule")
        if out is None:
            raise ValueError("select new output directory")
        return compile_run(path, h, out, **{**cfg, "options": Options(**cfg["options"])}, cost=cost)
    s = Schedule.read(root / "schedule.json")
    if s.digest() != manifest["schedule"]:
        raise ValueError("schedule digest mismatch")
    v = validate(h, c, s, True)
    if v.status != "VALID":
        return v.model_dump(mode="json")
    result = dict(status=v.status, semantics=semantics(h, c, s, qc))
    if result["semantics"] == "MISMATCH":
        result["status"] = "INVALID"
    if mode in ("replay", "all"):
        if v.model_dump(mode="json") != json.loads((root / "validation.json").read_bytes()):
            raise ValueError("replay mismatch")
        result["events"] = len(v.events)
    if mode in ("metrics", "all"):
        current = metrics(h, c, s, cost)
        if current != json.loads((root / "metrics.json").read_bytes()):
            raise ValueError("metrics mismatch")
        result["metrics"] = current
    return result

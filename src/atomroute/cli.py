"""AtomRoute command line. JSON stdout and nonzero exits for incomplete work."""

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

from .core import save
from .evidence import environment, seal, verify
from .frontend import load
from .hardware import Hardware
from .heuristic import Options
from .metrics import Cost, metrics
from .optimize import optimize
from .physical import Schedule
from .pipeline import compile_run, reproduce
from .profiles import portability
from .repair import repair
from .report import report_html
from .validation import semantics, validate


def parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="atomroute", description=__doc__)
    p.add_argument("-v", "--verbose", action="store_true", help="print complete JSON reports")
    cmd = p.add_subparsers(dest="cmd", required=True)
    cmd.add_parser("doctor")
    for key, actions in (
        ("architecture", ("inspect", "validate")),
        ("circuit", ("inspect",)),
        ("evidence", ("verify",)),
    ):
        x = cmd.add_parser(key)
        x.add_argument("action", choices=actions)
        x.add_argument("path", type=Path)
    for key in (
        "compile",
        "compare",
        "validate",
        "repair",
        "optimize",
        "visualize",
        "portability",
        "report",
        "reproduce",
        "benchmark",
        "qmap",
    ):
        x = cmd.add_parser(key)
        if key != "benchmark":
            x.add_argument("path", type=Path)
        if key not in ("validate", "portability", "report"):
            x.add_argument("--out", type=Path, help="new run directory")
        if key in ("report", "reproduce", "benchmark", "qmap"):
            if key == "benchmark":
                x.add_argument(
                    "--suite",
                    choices=["development", "evaluation", "followup", "cached"],
                    default="development",
                )
                x.add_argument("--external", action="store_true")
            if key == "qmap":
                x.add_argument("--mode", choices=["aware", "agnostic"], default="aware")
            if key == "reproduce":
                x.add_argument(
                    "--mode",
                    choices=["all", "replay", "metrics", "revalidate", "recompile"],
                    default="all",
                )
            continue
        x.add_argument("--arch", type=Path, required=True)
        if key in ("compile", "compare"):
            if key == "compile":
                x.add_argument(
                    "--method", choices=["baseline", "heuristic", "exact"], default="heuristic"
                )
            else:
                x.add_argument("--methods", default="baseline,heuristic,exact")
            x.add_argument("--horizon", type=int, default=200)
            x.add_argument(
                "--placement",
                choices=["interaction", "sequential", "random"],
                default="interaction",
            )
            x.add_argument("--lookahead", type=int, default=2)
            x.add_argument("--no-reuse", action="store_true")
            x.add_argument(
                "--serial",
                action="store_true",
                help="fixed placement, no parallelism or critical priority",
            )
        else:
            x.add_argument("--circuit", type=Path, required=True)
        if key in ("compile", "compare", "repair", "optimize"):
            x.add_argument("--seconds", type=float, default=15)
            x.add_argument("--seed", type=int, default=0)
            x.add_argument("--cost", type=Path)
        if key == "repair":
            x.add_argument("--attempts", type=int, default=32)
            x.add_argument("--window", type=int, default=100)
            x.add_argument("--policy", choices=["first", "makespan", "movement"], default="first")
        if key == "portability":
            x.add_argument("--target", type=Path, required=True)
        if key == "optimize":
            x.add_argument(
                "--objective",
                choices=["makespan_ns", "distance_um", "negative_log_score", "transfers"],
                default="makespan_ns",
            )
    return p


def execute(a) -> dict:
    cmd = a.cmd
    out = getattr(a, "out", None) or Path("runs") / datetime.now(timezone.utc).strftime(
        "%Y%m%dT%H%M%S%fZ"
    )
    if cmd == "doctor":
        return dict(status="OK", **environment())
    if cmd == "architecture":
        h = Hardware.read(a.path)
        return dict(
            status="VALID",
            profile=h.model,
            architecture=h.digest(),
            traps=len(h.traps),
            edges=len(h.edges),
            details=h.model_dump() if a.action == "inspect" else None,
        )
    if cmd == "circuit":
        _, c = load(a.path)
        return dict(status="OK", circuit=c.digest(), lifetimes=c.lifetimes(), **c.model_dump())
    if cmd in ("report", "evidence"):
        manifest = verify(a.path)
        if cmd == "report":
            return json.loads((a.path / "report.json").read_bytes())
        return dict(
            status="VERIFIED", files=len(manifest["files"]), recorded_status=manifest.get("status")
        )
    if cmd == "reproduce":
        return reproduce(a.path, a.mode, out)
    if cmd == "benchmark":
        from .benchmark import benchmark

        manifest = benchmark(out, a.suite, a.external)
        rows = json.loads((out / "rows.json").read_bytes())
        from collections import Counter

        counts = Counter(r["status"] for r in rows)
        return dict(
            status="OK" if set(counts) == {"VALID"} else "MIXED",
            out=str(out),
            attempts=manifest["attempts"],
            counts=counts,
        )
    if cmd == "qmap":
        from .qmap import external

        result = external(a.path, a.mode)
        out.mkdir(parents=True, exist_ok=False)
        save(out / "qmap.json", result)
        seal(out, mode=a.mode, circuit=result["circuit"])
        return dict(out=str(out), **result["imported"])
    h = Hardware.read(a.arch)
    cost = Cost.read(a.cost) if getattr(a, "cost", None) else Cost()
    if cmd in ("compile", "compare"):
        opt = Options(
            placement="sequential" if a.serial else a.placement,
            lookahead=a.lookahead,
            reuse=not a.no_reuse,
            parallel=not a.serial,
            grouping=not a.serial,
            critical=not a.serial,
            fixed_order=a.serial,
            cost=not a.serial,
        )

        def run(method, folder):
            result = compile_run(a.path, h, folder, method, a.seed, a.seconds, a.horizon, opt, cost)
            return dict(out=str(folder), **result)

        if cmd == "compile":
            return run(a.method, out)
        methods = a.methods.split(",")
        if len(set(methods)) != len(methods) or not set(methods) <= {
            "baseline",
            "heuristic",
            "exact",
        }:
            raise ValueError("invalid method list")
        out.mkdir(parents=True, exist_ok=False)
        reports = [run(m, out / m) for m in methods]
        status = "VALID" if all(r["status"] == "VALID" for r in reports) else "MIXED"
        save(out / "comparison.json", reports)
        seal(out, status=status)
        return dict(status=status, comparison=reports, out=str(out))
    q, c = load(a.circuit)
    s = Schedule.read(a.path)
    if cmd == "portability":
        return portability(h, Hardware.read(a.target), c, s)
    if cmd in ("validate", "visualize"):
        data = validate(h, c, s, a.verbose).model_dump(mode="json")
        if data["status"] == "VALID":
            data["semantics"] = semantics(h, c, s, q)
            if data["semantics"] == "MISMATCH":
                data["status"] = "INVALID"
            else:
                data["metrics"] = metrics(h, c, s)
        if cmd == "visualize":
            out.mkdir(parents=True, exist_ok=False)
            (out / "report.html").write_bytes(report_html(h, s, data).encode())
            save(out / "report.json", data)
            seal(out, status=data["status"])
            data["out"] = str(out)
        return data
    if cmd == "repair":
        candidate, info = repair(h, c, s, a.policy, a.attempts, a.window, a.seconds)
    else:
        candidate, info = optimize(h, c, s, a.objective, a.seconds, a.seed, cost)
    if candidate is None:
        out.mkdir(parents=True, exist_ok=False)
        s.write(out / "original.json")
        save(out / "report.json", info)
        seal(out, status=info["status"])
        return dict(out=str(out), **info)
    result = compile_run(
        a.circuit, h, out, cmd, a.seed, a.seconds, candidate=candidate, analysis=info, cost=cost
    )
    s.write(out / "original.json")
    meta = json.loads((out / "manifest.json").read_bytes())
    seal(
        out,
        **{
            k: v
            for k, v in meta.items()
            if k not in ("files", "environment", "schema_version", "run", "limitations")
        },
    )
    return dict(out=str(out), **result)


def main(argv=None) -> int:
    args = parser().parse_args(argv)
    try:
        data = execute(args)
        if not args.verbose and "out" in data:
            data = {k: v for k, v in data.items() if k not in ("events", "blocks", "analysis")}
        print(json.dumps(data, indent=2 if args.verbose else None, allow_nan=False))
        return 0 if data["status"] in ("OK", "VALID", "VERIFIED", "DIRECT") else 1
    except KeyboardInterrupt:
        print('{"status":"CANCELLED"}')
        return 130
    except Exception as exc:
        print(json.dumps(dict(status="TOOL_ERROR", error=f"{type(exc).__name__}: {exc}")))
        return 2


if __name__ == "__main__":
    sys.exit(main())

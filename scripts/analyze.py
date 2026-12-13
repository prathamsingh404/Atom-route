"""Recheck raw records before calculating statistics and a family plot."""

import gzip
import json
from collections import Counter
from pathlib import Path
from statistics import mean, median, quantiles, stdev

import matplotlib.pyplot as plt

from atomroute.core import save
from atomroute.evidence import verify
from atomroute.frontend import Circuit
from atomroute.hardware import Hardware
from atomroute.metrics import metrics
from atomroute.physical import Schedule
from atomroute.qmap import inspect_naviz
from atomroute.validation import validate


def audit(root: Path):
    manifest = verify(root)
    rows = json.loads((root / "rows.json").read_bytes())
    assert len(rows) == manifest["attempts"]

    def read(cls, key):
        raw = gzip.decompress((root / "objects" / (key + ".json.gz")).read_bytes())
        obj = cls.model_validate_json(raw)
        assert key == obj.digest()
        return obj

    for r in rows:
        if r["study"] == "external":
            path = root / (r["name"] + "-" + r["method"] + ".json")
            if r["status"] == "PARTIAL":
                result = json.loads(path.read_bytes())
                c = read(Circuit, r["circuit"])
                assert (
                    inspect_naviz(result["naviz"], [list(g.qubits) for g in c.gates], c.n)
                    == result["imported"]
                )
            continue
        h = read(Hardware, r["architecture"])
        c = read(Circuit, r["circuit"])
        if r["study"] == "repair":
            assert validate(h, c, read(Schedule, r["original"])).status == "INVALID"
            assert validate(h, c, read(Schedule, r["recompiled"])).status == "VALID"
        if r.get("schedule"):
            s = read(Schedule, r["schedule"])
            assert validate(h, c, s).status == "VALID"
            if "metrics" in r:
                assert metrics(h, c, s) == r["metrics"]
    print(root, Counter(r["status"] for r in rows))
    return rows


def summarize(rows):
    out = {}
    for study in ("scale", "corridor", "cached", "placement"):
        keys = sorted({(r["name"], r["n"]) for r in rows if r["study"] == study})
        for name, n in keys:
            group = [r for r in rows if r["study"] == study and r["name"] == name and r["n"] == n]
            ok = [r for r in group if r["status"] == "VALID"]
            d = dict(attempts=len(group), valid=len(ok))
            for key, values in [
                ("plan_s", [r["plan_s"] for r in ok]),
                ("makespan_ns", [r["metrics"]["makespan_ns"] for r in ok]),
            ]:
                if len(values) >= 2:
                    d[key] = dict(
                        first=values[0],
                        mean=mean(values),
                        median=median(values),
                        sd=stdev(values),
                        p90=quantiles(values, n=10, method="inclusive")[8],
                    )
            out[f"{study}-{name}-{n}"] = d
    return out


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    audit(Path("results/development"))
    rows = audit(Path("results/evaluation"))
    if Path("results/followup/manifest.json").exists():
        rows += audit(Path("results/followup"))
    if Path("results/cached/manifest.json").exists():
        rows += audit(Path("results/cached"))
    save("results/statistics.json", summarize(rows))
    groups = {}
    for r in rows:
        if r["study"] == "families" and r["status"] == "VALID":
            groups.setdefault(r["name"], {})[r["method"]] = r["metrics"]
    fig, ax = plt.subplots(1, 2, figsize=(11, 6), sharey=True)
    for panel, key, label in zip(
        ax, ["makespan_ns", "distance_um"], ["Scheduled duration", "Total path length"]
    ):
        for j, (method, color) in enumerate([("heuristic", "#12766e"), ("no-reuse", "#bc5528")]):
            values = [m[method][key] / m["baseline"][key] for m in groups.values()]
            panel.barh(
                [i + 0.34 * j for i in range(len(values))],
                values,
                height=0.31,
                color=color,
                label=method,
            )
        panel.axvline(1, ls="--", lw=1, color="#354652")
        panel.set_title(label, loc="left", weight="bold")
        panel.set_xlabel("Ratio to serial baseline")
        panel.spines[["top", "right", "left"]].set_visible(False)
    ax[0].set_yticks([i + 0.17 for i in range(len(groups))], list(groups))
    ax[0].invert_yaxis()
    ax[0].legend(frameon=False, loc="lower right", bbox_to_anchor=(0.92, 0))
    fig.tight_layout()
    fig.savefig("results/families.png", dpi=150)

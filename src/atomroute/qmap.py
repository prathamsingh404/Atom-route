"""Optional MQT QMAP 3.11.0 adapter for native CZ-only circuits."""

import json
import math
import re
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from time import perf_counter


def inspect_naviz(text: str, pairs: list[list[int]], n: int) -> dict:
    """Check discrete endpoints, transfer state and the paired SLM sites of the guide example."""
    pos = {}
    mobile = set()
    distance = 0.0
    transfers = segments = 0
    stages = []
    blocks = []

    def point(line):
        match = re.fullmatch(r"\(([-.\d]+),\s*([-.\d]+)\) atom(\d+)", line)
        if not match:
            raise ValueError(f"unexpected NAViz point {line}")
        x, y, a = match.groups()
        return int(a), (float(x), float(y))

    for block in text.split("@+"):
        lines = block.strip().splitlines()
        if not lines:
            continue
        if lines[0].startswith("atom "):
            for line in lines:
                a, p = point(line.removeprefix("atom "))
                if a in pos:
                    raise ValueError("duplicate atom")
                pos[a] = p
            continue
        kind, arg = lines[0].split(maxsplit=1)
        values = [x.strip() for x in lines[1:-1]] if arg == "[" else [arg]
        blocks.append(dict(kind=kind, values=values))
        if kind == "cz" and arg == "zone_cz0":
            if mobile:
                raise ValueError("mobile during CZ")
            sites = {xy: a for a, xy in pos.items() if 30 <= xy[0] <= 270 and 62 <= xy[1] <= 132}
            stage = [
                sorted((a, sites[x + 2, y])) for (x, y), a in sites.items() if (x + 2, y) in sites
            ]
            if 2 * len(stage) != len(sites):
                raise ValueError("unpaired illuminated atom")
            stages.append(stage)
        elif kind == "move":
            for line in values:
                a, p = point(line)
                if a not in mobile:
                    raise ValueError("unloaded movement")
                distance += math.dist(pos[a], p)
                pos[a] = p
                segments += 1
        elif kind in ("load", "store"):
            for line in values:
                a = int(line.removeprefix("atom"))
                if a not in pos or (a in mobile) == (kind == "load"):
                    raise ValueError("transfer state")
                if kind == "load":
                    mobile.add(a)
                else:
                    mobile.remove(a)
                transfers += 1
        else:
            raise ValueError(f"unsupported NAViz {kind}")
        if len(set(pos.values())) != len(pos):
            raise ValueError("duplicate endpoint")
    if mobile or set(pos) != set(range(n)):
        raise ValueError("incomplete final state")
    if sorted(p for stage in stages for p in stage) != sorted(sorted(p) for p in pairs):
        raise ValueError("logical CZ multiset mismatch")
    return dict(
        status="PARTIAL",
        cz_stages=len(stages),
        interactions=stages,
        segments=segments,
        transfers=transfers,
        distance_um=distance,
        blocks=blocks,
        checks="CZ multiset, load/store, endpoint uniqueness. No timing, continuous or beam certification.",
    )


def _worker(data):
    import mqt.qmap
    from mqt.core import load
    from mqt.qmap.na.zoned import (
        RoutingAgnosticCompiler,
        RoutingAwareCompiler,
        ZonedNeutralAtomArchitecture,
    )
    from qiskit import QuantumCircuit

    arch = ZonedNeutralAtomArchitecture.from_json_string(data["arch"])
    qc = QuantumCircuit(data["n"])
    for a, b in data["pairs"]:
        qc.cz(a, b)
    comp = (
        RoutingAwareCompiler(arch, log_level="E", max_nodes=100000)
        if data["mode"] == "aware"
        else RoutingAgnosticCompiler(arch, log_level="E")
    )
    native = load(qc)
    start = perf_counter()
    text = comp.compile(native)
    return dict(
        version=mqt.qmap.__version__,
        compile_s=perf_counter() - start,
        naviz=text,
        stats=comp.stats(),
    )


def external(path: str | Path, mode: str = "aware", seconds: float = 60) -> dict:
    from .core import sha
    from .frontend import load

    if mode not in ("aware", "agnostic"):
        raise ValueError("unknown QMAP compiler")
    qc, c = load(path)
    if not c.gates or any(g.kind != "cz" for g in c.gates):
        raise ValueError("QMAP adapter accepts CZ only")
    arch = Path("architectures/literature/qmap.json").read_text(encoding="utf8")
    data = dict(arch=arch, n=c.n, pairs=[list(g.qubits) for g in c.gates], mode=mode)
    with TemporaryDirectory() as tmp:
        r = subprocess.run(
            [sys.executable, "-I", "-m", "atomroute.qmap"],
            cwd=tmp,
            input=json.dumps(data),
            capture_output=True,
            text=True,
            timeout=seconds,
        )
    if r.returncode:
        raise RuntimeError(f"QMAP {r.returncode}: {r.stderr[-2000:]}")
    out = json.loads(r.stdout)
    try:
        imported = inspect_naviz(out["naviz"], data["pairs"], c.n)
    except ValueError as e:
        imported = dict(status="INCONCLUSIVE", reason=str(e))
    return dict(
        **out,
        mode=mode,
        circuit=c.digest(),
        arch_sha256=sha(arch.encode()),
        stderr=r.stderr,
        imported=imported,
    )


if __name__ == "__main__":
    print(json.dumps(_worker(json.load(sys.stdin))))

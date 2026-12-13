"""Run from repository root with python scripts/bell.py."""

from pathlib import Path

from atomroute.compiler import baseline
from atomroute.core import save
from atomroute.frontend import load
from atomroute.hardware import Hardware
from atomroute.metrics import metrics
from atomroute.validation import semantics, validate
from atomroute.visual import drawing, timeline

h = Hardware.read("architectures/synthetic/bell.json")
q, c = load("examples/bell.qasm")
s = baseline(h, c)
root = Path("examples/schedules")
s.write(root / "bell.json")
c.write(root / "circuit.json")
validate(h, c, s, True).write(root / "validation.json")
save(root / "metrics.json", dict(**metrics(h, c, s), semantics=semantics(h, c, s, q)))
for name, svg in [("layout", drawing(h, s)), ("timeline", timeline(s))]:
    (root / f"{name}.svg").write_bytes(svg.encode())
for name, ops in {
    "omission": [o for o in s.ops if o.kind != "cz"],
    "operands": [o.model_copy(update=dict(atoms=(1, 0))) if o.kind == "cz" else o for o in s.ops],
    "duplicate": [o.model_copy(update=dict(dst="i000")) if o.id == "m7" else o for o in s.ops],
    "crossing": [
        o.model_copy(update=dict(dst=f"i00{1 - o.atoms[0]}", duration=6, start=8))
        if o.id in ("m6", "m7")
        else o
        for o in s.ops
    ],
}.items():
    candidate = s.model_copy(update=dict(ops=tuple(ops)))
    target = h
    if name == "crossing":
        target = h.model_copy(update=dict(capacity={**h.capacity, "move": 2}))
        target.write("architectures/synthetic/parallel.json")
        candidate = candidate.model_copy(update=dict(architecture=target.digest()))
    candidate.write(f"examples/invalid_schedules/{name}.json")
    print(name, validate(target, c, candidate).issues[0].code)

from qiskit import QuantumCircuit

from atomroute.compiler import baseline
from atomroute.frontend import load, lower
from atomroute.hardware import zoned
from atomroute.heuristic import Options, heuristic
from atomroute.validation import semantics


def test_groups():
    h = zoned(4, 2, 2)
    q = QuantumCircuit(4)
    for _ in range(2):
        q.cz(0, 1)
        q.cz(2, 3)
    c = lower(q)
    for mode in ("greedy", "matching", "exact"):
        s = heuristic(h, c, Options(selection=mode))
        assert s.span < baseline(h, c).span
        assert semantics(h, c, s, q) == "NUMERICAL"
        assert s.span < heuristic(h, c, Options(reuse=False)).span


def test_examples():
    for path in ["bell", "ghz"]:
        qc, c = load(f"examples/{path}.qasm")
        h = zoned(c.n, movers=2)
        assert semantics(h, c, heuristic(h, c), qc) == "NUMERICAL"

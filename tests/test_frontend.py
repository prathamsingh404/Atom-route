import pytest
from qiskit import QuantumCircuit
from qiskit.quantum_info import Operator

from atomroute.frontend import load, lower, parse, reconstruct


def test_lower():
    for path in ("examples/bell.qasm", "examples/ghz.qasm"):
        q, c = load(path)
        assert Operator(q.remove_final_measurements(inplace=False)).equiv(
            Operator(reconstruct(c).remove_final_measurements(inplace=False))
        )
        assert c == lower(q)
        assert all(p < g.id for g in c.gates for p in g.pred)
        assert len(c.lifetimes()) == c.n


def test_reject():
    for text in [
        'OPENQASM 2.0; include "evil";',
        'OPENQASM 3; include "other";',
        "OPENQASM 3; qubit q; for int i in [0:1] { x q; }",
    ]:
        with pytest.raises(ValueError):
            parse(text)
    q = QuantumCircuit(2, 1)
    q.measure(0, 0)
    q.h(1)
    with pytest.raises(ValueError):
        lower(q)
    q = QuantumCircuit(1)
    q.reset(0)
    with pytest.raises(ValueError):
        lower(q)


def test_custom_barrier():
    c = lower(
        parse(
            "OPENQASM 2.0; gate foo x { U(0,0,1) x; } qreg q[2]; foo q[0]; barrier q; CX q[0],q[1];"
        )
    )
    assert any(g.kind == "barrier" and g.pred for g in c.gates)

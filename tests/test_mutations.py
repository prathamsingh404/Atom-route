from hypothesis import given
from hypothesis import strategies as st
from qiskit import QuantumCircuit

from atomroute.compiler import baseline
from atomroute.frontend import load, lower
from atomroute.hardware import zoned
from atomroute.physical import Op, Schedule
from atomroute.validation import semantics, validate


def test_spectator_and_disabled():
    q = QuantumCircuit(3)
    q.cz(0, 1)
    c = lower(q)
    h = zoned(3)
    s = baseline(h, c)
    for change, code in [
        (dict(spectator=30000), "SPECTATOR_EXPOSURE_VIOLATION"),
        (dict(interaction=3900), "INTERACTION_RANGE_VIOLATION"),
        (dict(edges=h.edges[1:]), "INVALID_TRANSPORT_EDGE"),
    ]:
        alt = h.model_copy(update=change)
        assert (
            validate(alt, c, s.model_copy(update=dict(architecture=alt.digest()))).issues[0].code
            == code
        )
    assert validate(h, c, s.model_copy(update=dict(ops=s.ops[1:]))).status == "INVALID"


def test_distinct_classical_targets():
    qc, c = load("examples/bell.qasm")
    h = zoned()
    s = baseline(h, c)
    wrong = qc.remove_final_measurements(inplace=False)
    wrong.measure_all()
    assert semantics(h, c, s, wrong) == "NUMERICAL"
    wrong = QuantumCircuit(2, 2)
    wrong.h(0)
    wrong.cx(0, 1)
    wrong.measure([0, 1], [1, 0])
    assert semantics(h, c, s, wrong) == "MISMATCH"


@given(st.integers(0, 10000))
def test_shift(shift):
    q = QuantumCircuit(1)
    q.rz(0.2, 0)
    c = lower(q)
    h = zoned()
    s = Schedule(
        architecture=h.digest(),
        circuit=c.digest(),
        mapping=(0,),
        initial=("s000",),
        method="hand",
        ops=(Op(id="a", kind="rz", gate=0, start=shift, duration=1, atoms=(0,), params=(0.2,)),),
    )
    assert validate(h, c, s).status == "VALID" and s.span == 1

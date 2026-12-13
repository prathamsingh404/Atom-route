import pytest

from atomroute.compiler import baseline
from atomroute.frontend import load
from atomroute.hardware import Hardware
from atomroute.metrics import metrics
from atomroute.validation import semantics, validate


def test_bell():
    h = Hardware.read("architectures/synthetic/bell.json")
    qc, c = load("examples/bell.qasm")
    s = baseline(h, c)
    assert semantics(h, c, s, qc) == "NUMERICAL"
    assert metrics(h, c, s)["distance_um"] == 40
    for idx, change, code in [
        (0, dict(params=(1.0,)), "INCORRECT_GATE_PARAMETER"),
        (-1, dict(bits=(0,)), "MEASUREMENT_MAPPING_VIOLATION"),
        (0, dict(start=60), "DEPENDENCY_VIOLATION"),
    ]:
        ops = list(s.ops)
        ops[idx] = ops[idx].model_copy(update=change)
        assert validate(h, c, s.model_copy(update=dict(ops=tuple(ops)))).issues[0].code == code
    with pytest.raises(ValueError):
        baseline(h.model_copy(update=dict(edges=())), c)

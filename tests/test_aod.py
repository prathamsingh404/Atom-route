from atomroute.aod import coupled
from atomroute.frontend import load
from atomroute.heuristic import heuristic
from atomroute.validation import validate


def test_coupling():
    h = coupled()
    _, c = load("examples/small.qasm")
    s = heuristic(h, c)
    assert s.span == 22 and sum(o.kind == "load" for o in s.ops) == 4
    assert (
        validate(h, c, s.model_copy(update={"ops": s.ops[1:]})).issues[0].code
        == "TRANSFER_ALIGNMENT_VIOLATION"
    )
    for beams, code in [
        (((1, 0), (0, 0)), "AOD_COLUMN_ORDER_VIOLATION"),
        (((0, 1), (1, 0)), "AOD_ROW_ORDER_VIOLATION"),
        (((0, 0), (0, 1)), "AOD_SHARED_AXIS_VIOLATION"),
    ]:
        other = h.model_copy(update=dict(beams=beams))
        assert (
            validate(other, c, s.model_copy(update=dict(architecture=other.digest())))
            .issues[0]
            .code
            == code
        )

import pytest

from atomroute.frontend import Circuit
from atomroute.hardware import zoned
from atomroute.physical import Op, Schedule, Violation
from atomroute.replay import sweep


def manual():
    h = zoned()
    c = Circuit(n=2, bits=0, gates=(), phase=0.0)
    o = Op(id="out", kind="move", atoms=(0,), src="s000", dst="i000", start=0, duration=5)
    return (
        h,
        c,
        Schedule(
            architecture=h.digest(),
            circuit=c.digest(),
            mapping=(0, 1),
            initial=("s000", "s001"),
            method="hand",
            ops=(o,),
        ),
    )


def test_hand(tmp_path):
    h, c, s = manual()
    s.write(tmp_path / "s")
    assert Schedule.read(tmp_path / "s") == s
    a, b = list(sweep(h, s))
    assert a[2] == {1: "s001"} and b[2][0] == "i000" and b[0] == 5
    for change, code in [
        (dict(initial=("s000", "s000")), "DUPLICATE_OCCUPANCY"),
        (dict(ops=(s.ops[0].model_copy(update={"src": "s001"}),)), "INVALID_SOURCE_OCCUPANCY"),
    ]:
        with pytest.raises(Violation, match=code):
            list(sweep(h, s.model_copy(update=change)))

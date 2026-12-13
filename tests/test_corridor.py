from atomroute.corridor import corridor
from atomroute.frontend import load
from atomroute.heuristic import heuristic
from atomroute.validation import validate


def test_buffer():
    h = corridor(4)
    _, c = load("examples/small.qasm")
    s = heuristic(h, c)
    assert len(s.ops) == 13
    assert validate(h, c, s).status == "VALID"

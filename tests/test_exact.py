from atomroute.exact import solve
from atomroute.frontend import load
from atomroute.hardware import zoned
from atomroute.validation import semantics


def test_reference():
    h = zoned()
    q, c = load("examples/small.qasm")
    s, m = solve(h, c, horizon=24)
    assert s.span == 24 and m["status"] == "OPTIMAL" and m["gap"] == 0
    assert semantics(h, c, s, q) == "NUMERICAL"
    assert solve(h, c, 23)[1]["status"] == "INFEASIBLE"
    assert solve(h, c, seconds=0)[1]["status"] == "UNKNOWN"

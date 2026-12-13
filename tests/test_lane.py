from atomroute.frontend import load
from atomroute.heuristic import heuristic
from atomroute.profiles import geometric, lanes, portability
from atomroute.validation import validate


def test_lanes():
    a, b, ideal = lanes(), lanes(shared=False), geometric()
    _, c = load("examples/small.qasm")
    s = heuristic(a, c)
    assert sum(o.kind == "move" for o in s.ops) == 8
    assert (
        portability(ideal, a, c, heuristic(ideal, c))["report"]["issues"][0]["code"]
        == "INVALID_TRANSPORT_EDGE"
    )
    assert portability(a, a, c, s)["status"] == "DIRECT"
    from atomroute.physical import Op

    moves = tuple(
        Op(id=str(i), atoms=(i,), start=0, duration=3, src=f"s00{i}", dst=f"b{i}", kind="move")
        for i in range(2)
    )
    assert (
        validate(a, c, s.model_copy(update=dict(ops=moves))).issues[0].code
        == "LANE_CAPACITY_EXCEEDED"
    )
    assert (
        validate(b, c, s.model_copy(update=dict(ops=moves, architecture=b.digest()))).issues[0].code
        == "MISSING_LOGICAL_GATE"
    )

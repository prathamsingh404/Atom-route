from test_replay import manual

from atomroute.frontend import load
from atomroute.hardware import zoned
from atomroute.physical import Op
from atomroute.validation import validate


def test_cross():
    _, c, s = manual()
    h = zoned(movers=2)
    moves = tuple(
        Op(
            id=str(i),
            atoms=(i,),
            kind="move",
            start=1,
            duration=6,
            src=f"s00{i}",
            dst=f"i00{1 - i}",
        )
        for i in range(2)
    )
    s = s.model_copy(update=dict(architecture=h.digest(), ops=moves))
    issue = validate(h, c, s).issues[0]
    assert issue.code == "MIN_SEPARATION_VIOLATION" and "0 nm at 4 ns" in issue.observed
    for field, val, code in [
        ("architecture", "foo", "ARCHITECTURE_HASH_MISMATCH"),
        ("mapping", (0, 0), "INVALID_MAPPING"),
    ]:
        assert validate(h, c, s.model_copy(update={field: val})).issues[0].code == code
    assert (
        validate(zoned(), c, s.model_copy(update=dict(architecture=zoned().digest())))
        .issues[0]
        .code
        == "RESOURCE_OVERLAP"
    )


def test_direct():
    h, _, s = manual()
    _, c = load("examples/small.qasm")
    a = s.ops[0]
    b = Op(id="b", kind="move", atoms=(1,), src="s001", dst="i001", start=5, duration=5)
    g = Op(id="g", kind="cz", atoms=(0, 1), start=10, duration=4, gate=0)

    def report(*ops):
        return validate(h, c, s.model_copy(update=dict(circuit=c.digest(), ops=ops)), True)

    assert report(a, b, g).status == "VALID"
    for ops, code in [
        ((a, b), "MISSING_LOGICAL_GATE"),
        ((g,), "GATE_OUTSIDE_SUPPORTED_ZONE"),
        ((a, b, g.model_copy(update=dict(atoms=(1, 0)))), "INCORRECT_OPERANDS"),
        ((a, b.model_copy(update=dict(dst="i000"))), "OCCUPIED_DESTINATION"),
        ((a.model_copy(update=dict(duration=1)),), "TRANSPORT_SPEED_VIOLATION"),
        ((a, b, g, g.model_copy(update=dict(id="d", start=14))), "DUPLICATE_LOGICAL_GATE"),
    ]:
        assert report(*ops).issues[0].code == code

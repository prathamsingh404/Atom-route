from atomroute.compiler import baseline
from atomroute.frontend import load
from atomroute.hardware import zoned
from atomroute.parallel import batch
from atomroute.placement import placement
from atomroute.validation import validate


def test_parallel():
    h = zoned(4, movers=2)
    _, c = load("examples/ghz.qasm")
    for name in ("sequential", "random", "interaction"):
        p = placement(h, c, name, 42)
        assert len(set(p)) == 3 and p == placement(h, c, name, 42)
    s = baseline(h, c)
    combined = s.model_copy(update=dict(ops=tuple(batch(h, list(s.ops)))))
    assert combined.span < s.span and validate(h, c, combined).status == "VALID"

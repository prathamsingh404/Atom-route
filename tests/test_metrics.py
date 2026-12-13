from atomroute.aod import coupled
from atomroute.compiler import baseline
from atomroute.frontend import load
from atomroute.metrics import Cost, metrics
from atomroute.optimize import optimize, pareto


def test_cost():
    h = coupled()
    _, c = load("examples/small.qasm")
    s = baseline(h, c)
    best, log = optimize(h, c, s)
    m = metrics(h, c, best)
    assert m["transfers"] == 8 and m["movement_batches"] == 2 and m["moves"] == 4
    assert best.span < s.span and best.digest() in log["pareto"]
    bad = metrics(h, c, best, Cost(transfer=0.0))
    assert bad["synthetic_score"] == 0 and bad["negative_log_score"] is None
    assert metrics(h, c, best, Cost(loss_per_um=0.1))["synthetic_score"] < m["synthetic_score"]
    assert not pareto([{"status": "INVALID"}], ("distance_um",))

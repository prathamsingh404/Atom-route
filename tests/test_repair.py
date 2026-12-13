from atomroute.aod import coupled
from atomroute.frontend import load
from atomroute.hardware import Hardware
from atomroute.heuristic import heuristic
from atomroute.physical import Schedule
from atomroute.repair import repair
from atomroute.validation import semantics


def test_repair():
    qc, c = load("examples/bell.qasm")
    for name in ("duplicate", "crossing", "omission"):
        h = Hardware.read(
            "architectures/synthetic/" + ("parallel" if name == "crossing" else "bell") + ".json"
        )
        s = Schedule.read(f"examples/invalid_schedules/{name}.json")
        fixed, log = repair(h, c, s, "makespan")
        if name == "omission":
            assert not fixed and log["status"] == "UNRESOLVED"
        else:
            assert semantics(h, c, fixed, qc) == "NUMERICAL"
        assert not repair(h, c, s, attempts=0)[0]


def test_restore():
    h = coupled()
    qc, c = load("examples/small.qasm")
    s = heuristic(h, c)
    assert repair(h, c, s.model_copy(update=dict(ops=s.ops[1:])))[0]


def test_split():
    from test_replay import manual

    h, c, s = manual()
    o = s.ops[0]
    second = o.model_copy(update=dict(id="two", src="s001", dst="i001", atoms=(1,)))
    fixed, data = repair(h, c, s.model_copy(update=dict(ops=(o, second))))
    assert fixed.span == 10 and data["added_ns"] == 5

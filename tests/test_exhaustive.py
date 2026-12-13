from atomroute.exact import solve
from atomroute.exhaustive import enumerate_optimum
from atomroute.frontend import load
from atomroute.hardware import Edge, Trap, Zone, zoned


def test_crosscheck():
    h = zoned()
    _, c = load("examples/small.qasm")
    buffer = h.model_copy(
        update=dict(
            zones={**h.zones, "via": Zone(kind="buffer", capacity=1, gates=())},
            traps={**h.traps, "mid": Trap(zone="via", xy=(0, 5000))},
            edges=tuple(e for e in h.edges if e.src != "s000")
            + (Edge(src="s000", dst="mid", duration=3), Edge(src="mid", dst="i000", duration=4)),
        )
    )
    for arch, H, value in [(h, 24, 24), (h, 23, None), (buffer, 40, 26), (zoned(3), 30, 24)]:
        s, m = solve(arch, c, H)
        assert enumerate_optimum(arch, c, H) == value == (s.span if s else None)
    _, bell = load("examples/bell.qasm")
    s, meta = solve(h, bell)
    print(meta)
    assert meta["status"] == "OPTIMAL"
    assert enumerate_optimum(h, bell) == s.span == 42

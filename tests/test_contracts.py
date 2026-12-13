import pytest
from qiskit import QuantumCircuit

from atomroute.compiler import baseline
from atomroute.frontend import lower
from atomroute.hardware import Edge, Hardware, Trap, Zone, zoned
from atomroute.routing import NoRoute, graph, route
from atomroute.validation import validate


def test_readout_and_one_way():
    base = zoned()
    store = Zone(kind="storage", capacity=2, gates=("rx", "rz"))
    read = Zone(kind="readout", capacity=1, gates=("measure",))
    h = Hardware(
        **{
            **base.model_dump(),
            "traps": {**base.traps, "r": Trap(xy=(0, -2000), zone="read", kind="readout")},
            "zones": {**base.zones, "store": store, "read": read},
            "edges": base.edges + (Edge(src="s000", dst="r", duration=1),),
        }
    )
    q = QuantumCircuit(1, 1)
    q.measure(0, 0)
    c = lower(q)
    s = baseline(h, c)
    assert s.ops[0].dst == "r" and validate(h, c, s, True).events[-1]["measured"] == [0]
    with pytest.raises(NoRoute):
        route(h, graph(h), "r", "s000", set())


def test_malformed(tmp_path):
    p = tmp_path / "architecture"
    p.write_text('{"traps":{"a":1,"a":2}}')
    with pytest.raises(ValueError, match="duplicate JSON key"):
        Hardware.read(p)


def test_standing_obstacle_cache():
    h = zoned()
    g = graph(h)
    with pytest.raises(NoRoute):
        route(h, g, "s000", "i000", {"i000"})
    assert route(h, g, "s000", "i000", set())[0].dst == "i000"

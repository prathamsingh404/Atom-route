import pytest

from atomroute.hardware import Hardware, travel, zoned


def test_roundtrip(tmp_path):
    a = zoned()
    a.write(tmp_path / "a")
    assert Hardware.read(tmp_path / "a") == a
    assert travel(25, 5) == 1 and travel(26, 5) == 2
    for update in [
        dict(time="ms"),
        dict(edges=a.edges * 2),
        dict(speed=1),
        dict(capacity={}),
        dict(traps={}),
        dict(clearance=0),
    ]:
        with pytest.raises(ValueError):
            Hardware(**{**a.model_dump(), **update})

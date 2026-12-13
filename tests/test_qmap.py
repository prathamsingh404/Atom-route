import pytest

from atomroute.qmap import external, inspect_naviz


def test_external():
    pytest.importorskip("mqt.qmap")
    result = external("examples/small.qasm")
    assert result["imported"]["interactions"] == [[[0, 1]]]
    assert result["imported"]["segments"] > 0
    with pytest.raises(ValueError):
        inspect_naviz(result["naviz"], [], 2)

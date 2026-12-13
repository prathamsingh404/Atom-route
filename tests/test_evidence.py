import pytest

from atomroute.evidence import seal, verify


def test_tamper(tmp_path):
    p = tmp_path / "data"
    p.write_bytes(b"trace")
    seal(tmp_path)
    assert verify(tmp_path)["files"]
    p.write_bytes(b"changed")
    with pytest.raises(ValueError):
        verify(tmp_path)

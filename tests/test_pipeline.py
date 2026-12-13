from pathlib import Path

import pytest

from atomroute.hardware import zoned
from atomroute.pipeline import compile_run, reproduce


@pytest.mark.parametrize("method", ["baseline", "heuristic", "exact"])
def test_end_to_end(method, tmp_path):
    out = tmp_path / "run"
    h = zoned()
    report = compile_run(Path("examples/bell.qasm"), h, out, method)
    assert report["status"] == "VALID"
    assert reproduce(out)["metrics"] == report["metrics"]
    assert reproduce(out, "recompile", tmp_path / "fresh")["status"] == "VALID"
    assert "Execution replay" in (out / "report.html").read_text(encoding="utf8")


def test_escape(tmp_path):
    h = zoned().model_copy(update={"name": "</script><script>alert(1)</script>"})
    compile_run(Path("examples/small.qasm"), h, tmp_path / "r")
    assert "</script><script>" not in (tmp_path / "r/report.html").read_text(encoding="utf8")

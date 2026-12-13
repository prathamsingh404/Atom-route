import json

from atomroute.cli import main


def test_cli(tmp_path, capsys):
    arch = ["--arch", "architectures/synthetic/bell.json"]
    dest = str(tmp_path / "demo")
    assert main(["compile", "examples/bell.qasm", *arch, "--out", dest]) == 0
    assert json.loads(capsys.readouterr().out)["status"] == "VALID"
    assert main(["evidence", "verify", dest]) == 0
    assert main(["reproduce", dest]) == 0
    assert (
        main(
            [
                "validate",
                "examples/invalid_schedules/omission.json",
                *arch,
                "--circuit",
                "examples/bell.qasm",
            ]
        )
        == 1
    )
    assert (
        main(
            [
                "compile",
                "examples/small.qasm",
                *arch,
                "--method",
                "exact",
                "--horizon",
                "1",
                "--out",
                str(tmp_path / "empty"),
            ]
        )
        == 1
    )
    assert main(["compile", "missing", *arch]) == 2

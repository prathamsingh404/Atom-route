"""Content inventories. Hashes identify bytes, not the person who produced them."""

import json
import os
import platform
import subprocess
import sys
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path

from .core import save, sha


def environment() -> dict:
    packages = {}
    for name in (
        "atomroute",
        "ortools",
        "pydantic",
        "networkx",
        "qiskit",
        "qiskit-qasm3-import",
        "scipy",
        "numpy",
        "mqt.qmap",
        "mqt.core",
    ):
        try:
            packages[name] = version(name)
        except PackageNotFoundError:
            pass
    try:
        rev = subprocess.check_output(
            ["git", "rev-parse", "HEAD"], text=True, stderr=subprocess.DEVNULL
        ).strip()
        dirty = bool(
            subprocess.check_output(["git", "status", "--porcelain", "--untracked-files=no"])
        )
    except (OSError, subprocess.CalledProcessError):
        rev, dirty = None, None
    return dict(
        python=sys.version,
        platform=platform.platform(),
        cpu=platform.processor(),
        threads=os.cpu_count(),
        packages=packages,
        revision=rev,
        tracked_changes=dirty,
    )


def inventory(root: Path) -> dict:
    paths = sorted(root.rglob("*"))
    if any(p.is_symlink() for p in paths):
        raise ValueError("symlink in evidence")
    return {
        p.relative_to(root).as_posix(): sha(p.read_bytes())
        for p in paths
        if p.is_file() and p != root / "manifest.json"
    }


def seal(root: Path, **meta) -> dict:
    manifest = dict(
        schema_version=1,
        run=root.name,
        environment=environment(),
        files=inventory(root),
        limitations="Synthetic models. Unsigned SHA-256 inventory. External results have separate scope.",
        **meta,
    )
    save(root / "manifest.json", manifest)
    return manifest


def verify(root: Path) -> dict:
    expected = json.loads((root / "manifest.json").read_bytes())
    files = inventory(root)
    if not files or expected.get("schema_version") != 1 or files != expected.get("files"):
        raise ValueError("evidence inventory mismatch")
    return expected

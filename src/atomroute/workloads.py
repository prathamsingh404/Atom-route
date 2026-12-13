"""Deterministic workloads with explicit topology and random seeds."""

from math import pi
from random import Random

import networkx as nx
from qiskit import QuantumCircuit

FAMILIES = (
    "ghz",
    "line",
    "grid",
    "star",
    "qft",
    "increment",
    "qaoa-line",
    "qaoa-grid",
    "qaoa-regular",
    "chain",
    "sparse",
    "dense",
    "pairs",
)


def generate(name: str, n: int, seed: int = 0) -> QuantumCircuit:
    if n < 2 or name not in FAMILIES:
        raise ValueError("unknown family or too few wires")
    qc = QuantumCircuit(n)
    line = [(i, i + 1) for i in range(n - 1)]
    width = max(2, int(n**0.5))
    grid = [(i, i + 1) for i in range(n - 1) if (i + 1) % width] + [
        (i, i + width) for i in range(n - width)
    ]
    if name == "ghz":
        qc.h(0)
        for a, b in line:
            qc.cx(a, b)
    elif name == "qft":
        for j in reversed(range(n)):
            qc.h(j)
            for i in reversed(range(j)):
                qc.cp(pi / 2 ** (j - i), j, i)
        for i in range(n // 2):
            qc.swap(i, n - 1 - i)
    elif name == "increment":
        for i in reversed(range(1, n)):
            qc.mcx(list(range(i)), i)
        qc.x(0)
    elif name.startswith("qaoa"):
        edges = {"qaoa-line": line, "qaoa-grid": grid}.get(name)
        if edges is None:
            edges = sorted(nx.random_regular_graph(3, n, seed).edges)
        qc.h(range(n))
        for a, b in edges:
            qc.rzz(0.4, a, b)
        qc.rx(0.6, range(n))
    else:
        if name in ("line", "grid", "star"):
            qc.h(range(n))
        if name == "pairs":
            edges = [(i, i + 1) for i in range(0, n - 1, 2)] * 2
        elif name == "chain":
            edges = [pair for pair in line for _ in range(2)]
        elif name == "star":
            edges = [(0, i) for i in range(1, n)]
        elif name == "line":
            edges = line
        elif name == "grid":
            edges = grid
        else:
            rng = Random(seed)
            edges = [
                (i, j)
                for i in range(n)
                for j in range(i + 1, n)
                if rng.random() < (min(1, 3 / n) if name == "sparse" else 0.7)
            ]
        for a, b in edges:
            qc.cz(a, b)
    return qc

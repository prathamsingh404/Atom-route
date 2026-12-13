"""Trusted circuit inputs become deterministic native per-wire dependencies."""

import re
from pathlib import Path

import qiskit
from qiskit import QuantumCircuit, qasm2, qasm3, transpile
from qiskit.circuit import Gate as QGate

from .core import Record
from .hardware import GateName


class Gate(Record):
    id: int
    kind: GateName
    qubits: tuple[int, ...]
    params: tuple[float, ...] = ()
    bits: tuple[int, ...] = ()
    pred: tuple[int, ...] = ()
    origin: int


class Circuit(Record):
    n: int
    bits: int
    gates: tuple[Gate, ...]
    phase: float
    frontend: str = qiskit.__version__
    basis: str = "rx,rz,cz / level 0 per instruction / no coupling map"

    def lifetimes(self) -> dict[int, tuple[int, int]]:
        result = {}
        for g in self.gates:
            for q in g.qubits:
                result[q] = (result.get(q, (g.id,))[0], g.id)
        return result


def parse(text: str) -> QuantumCircuit:
    header = re.sub(r"//[^\n]*|/\*.*?\*/", " ", text, flags=re.S).lstrip()
    try:
        if re.match(r"OPENQASM\s+3\b", header):
            import openqasm3

            program = openqasm3.parse(text)
            for node in program.statements:
                name = type(node).__name__
                if name == "Include" and node.filename == "stdgates.inc":
                    continue
                if name not in {
                    "QubitDeclaration",
                    "ClassicalDeclaration",
                    "QuantumGate",
                    "QuantumGateDefinition",
                    "QuantumBarrier",
                    "QuantumMeasurementStatement",
                }:
                    raise ValueError(f"unsupported {name} at {node.span}")
            return qasm3.loads(text)
        # Qiskit's internal qelib1 is available without filesystem search.
        if re.search(
            r'\binclude\s*(?!"qelib1\.inc")\S', header.replace('include "qelib1.inc";', "")
        ):
            raise ValueError("untrusted include")
        return qasm2.loads(text, include_path=())
    except Exception as exc:
        raise ValueError(f"QASM input: {exc}") from exc


def load(path: str | Path) -> tuple[QuantumCircuit, Circuit]:
    qc = parse(Path(path).read_text(encoding="utf-8-sig"))
    return qc, lower(qc)


def lower(qc: QuantumCircuit) -> Circuit:
    if not qc.num_qubits or qc.parameters:
        raise ValueError("need qubits and bound parameters")
    gates = []
    last = {}
    measured = set()
    written = set()
    phase = float(qc.global_phase)
    cache = {}
    for i, item in enumerate(qc.data):
        op = item.operation
        qs = tuple(qc.find_bit(q).index for q in item.qubits)
        bits = tuple(qc.find_bit(b).index for b in item.clbits)
        if measured and op.name not in ("barrier", "measure"):
            raise ValueError(f"nonterminal measurement before instruction {i}")
        if op.name == "measure":
            if measured.intersection(qs) or written.intersection(bits):
                raise ValueError(f"repeated measurement or write at {i}")
            measured.update(qs)
            written.update(bits)
        if op.name in ("barrier", "measure"):
            parts = [(op.name, qs, ())]
        elif isinstance(op, QGate) and not bits:
            # Cache standard library gates only. Custom definitions can share a name.
            key = (
                (
                    op.base_class,
                    op.name,
                    tuple(str(x) for x in op.params),
                    getattr(op, "ctrl_state", None),
                )
                if getattr(op, "_standard_gate", None) is not None
                else None
            )
            if key is None or key not in cache:
                small = QuantumCircuit(len(qs))
                small.append(op, range(len(qs)))
                try:
                    native = transpile(
                        small,
                        basis_gates=["rx", "rz", "cz"],
                        optimization_level=0,
                        seed_transpiler=0,
                    )
                except Exception as exc:
                    raise ValueError(f"cannot lower {op.name} at {i}: {exc}") from exc
                if key is not None:
                    cache[key] = native
            else:
                native = cache[key]
            phase += float(native.global_phase)
            parts = [
                (
                    x.operation.name,
                    tuple(qs[native.find_bit(q).index] for q in x.qubits),
                    tuple(map(float, x.operation.params)),
                )
                for x in native.data
            ]
        else:
            raise ValueError(f"unsupported {op.name} at instruction {i}")
        for name, wires, params in parts:
            pred = tuple(sorted({last[q] for q in wires if q in last}))
            gate = Gate(
                id=len(gates),
                kind=name,
                qubits=wires,
                params=params,
                bits=bits,
                pred=pred,
                origin=i,
            )
            gates.append(gate)
            last.update(dict.fromkeys(wires, gate.id))
    return Circuit(n=qc.num_qubits, bits=qc.num_clbits, gates=tuple(gates), phase=phase)


def reconstruct(c: Circuit, gates=None) -> QuantumCircuit:
    qc = QuantumCircuit(c.n, c.bits, global_phase=c.phase)
    for g in c.gates if gates is None else gates:
        getattr(qc, g.kind)(*g.params, *g.qubits, *g.bits)
    return qc

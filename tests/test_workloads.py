from qiskit.quantum_info import Operator

from atomroute.frontend import lower, reconstruct
from atomroute.workloads import FAMILIES, generate


def test_families():
    for family in FAMILIES:
        qc = generate(family, 4, 19)
        assert Operator(qc).equiv(Operator(reconstruct(lower(qc))))

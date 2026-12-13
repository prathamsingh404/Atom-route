# Independent audit protocol

Start with source QASM and the approved architecture. The validator need not
import a compiler or read an earlier report. The CLI reloads both inputs. API
callers providing a Circuit directly are responsible for its provenance.

1. Parse the schemas. Reject unknown fields, nonfinite numbers, invalid
   references, illegal gate support and inconsistent speed limits. Schema
   errors exit 2. Recorded JSON hashes bind a proposal to canonical inputs.
2. Check the logical-to-atom permutation, storage placement and initial
   pairwise clearance. Check the AOD block grammar where selected.
3. Sort event times, finish operations, commit arrivals, then check every
   starting operation against the same held state. Reserve destinations before
   removing departures. Measured atoms are consumed and remain obstacles.
4. Rebuild resource usage using the trusted controls. Check motion edges,
   durations, availability, overlapping atom use, zone capacity, native
   permissions, interaction range and spectator distance.
5. On every event interval, inspect moving pairs and moving versus held atoms
   at the analytical minimum. Static pairs were checked initially or at
   arrival. Exact equality to clearance passes.
6. Match IDs, kinds, ordered operands, radians, predecessor completion and
   classical outputs. Require each native gate exactly once. The stricter
   ordered operand rule catches an IR mismatch even for symmetric CZ.
7. Reconstruct the chronological unitary prefix through the inverse mapping.
   Compare with Qiskit Operator up to phase with absolute and relative
   tolerances of 1e-9 through eight wires by default. Compare original terminal
   wire-to-bit pairs separately. Larger schedules receive structural checks.

`VALID` is scoped to the supplied profile. `INVALID` reports the first
blocking fault with its affected operations, atoms, interval, resource where
applicable, and repair suggestion. Later violations might be obscured until
that fault is fixed. A failed planner may return FAILED before a candidate can
be exported. UNSUPPORTED, INCONCLUSIVE, TOOL_ERROR and NOT_RUN are distinct
states in the schema. A solver status belongs to a different layer. QMAP
PARTIAL refers only to the checks listed in its imported record.

## Directly inspectable failures

|Fixture|Architecture|First expected fault|
|---|---|---|
|crossing|parallel.json|MIN_SEPARATION_VIOLATION at 11 ns|
|duplicate|bell.json|OCCUPIED_DESTINATION|
|omission|bell.json|DEPENDENCY_VIOLATION on a successor|
|operands|bell.json|INCORRECT_OPERANDS|

Use examples/bell.qasm with the JSON files under examples/invalid_schedules.
The isolated single-CZ omission produces MISSING_LOGICAL_GATE. Direct fixtures
in tests/test_validation.py and test_replay.py avoid any compiler assumptions.
See test_geometry for fractional overlaps and property checks, test_mutations
for controlled valid shifts and disabled edges, test_aod and test_lane for
transport-specific counterexamples. Solver extraction requires successful
validation. Enumeration generates actions independently and uses the validator
as its transition oracle. These mechanisms still share trusted input semantics.

For an audit, keep the source and architecture outside the generator's write
control and compare their hashes against a trusted record. An unsigned manifest
cannot stop someone from replacing both files and hashes. No code here provides
a cryptographic attestation, optical calibration or hardware safety guarantee.

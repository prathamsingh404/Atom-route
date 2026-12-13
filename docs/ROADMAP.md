# Release gates

Read sections 63–65 of [the contract](MASTER_SPEC.md) for acceptance tests. See
[reviews](DEVELOPMENT_LOG.md) for decisions and [coverage](REQUIREMENTS_TRACEABILITY.md)
for exceptions. Work in order, validating every transition.

0. Check dependencies and prior art, import two qubits.
1. Reject invalid architecture and preserve Bell semantics through lowering.
2. Round-trip timed instructions and replay occupancy from events.
3. Break hand-authored traces, including interior collisions.
4. Route and verify Bell before scaling.
5. Compare ready-front scheduling and reuse with serial transport.
6. Check restricted CP-SAT optima against independent enumeration.
7. Enforce directed lanes and shared controls.
8. Test a synchronous coupled-beam subset.
9. Bound repair proposals and recheck downstream events.
10. Score validated traces and study parameter changes.
11. Run a real external compiler and delineate interchange.
12. Freeze workloads, measure failures and successes.
13. Verify CLI, evidence, CI configuration, clean installation and report.

# Requirements and audit index

Sections refer to [the original specification](MASTER_SPEC.md). Complete
means within the documented version 1 contract. Partial records a narrower
result or optional work still outstanding. See the [phase reviews](DEVELOPMENT_LOG.md).

|Sections|Status|Evidence and scope|
|---|---|---|
|0–6|Complete for v1|CPU package, AGENTS, phase records, explicit non-goals and tests|
|7|Partial|Research log, feature matrix, external notes. Some publications and code rights remain unverified. No exhaustive novelty review.|
|8–12|Complete|pyproject, lock, core, architecture and mathematical notes. Coherent modules replace empty package scaffolding.|
|13–15|Complete|Hardware schema, zone membership, availability, readout and directed masks. test_hardware and test_contracts|
|16–18|Complete for profiles|Discrete, finite geometric, lane, synchronous occupied AOD blocks. No global rotations. test_lane, test_aod and test_mutations|
|19–22|Complete for static subset|frontend, physical and replay. Metadata split across IR, schedule and manifest. Schema, examples and direct tests|
|23–25|Complete for implemented policies|Weighted placement, seeded trials, assignment, ready subsets, Dijkstra and controls. No commutation relaxation|
|26–29|Complete for profiles|Conservative reservation batches, event-driven occupancy, rational minima, diagnostic codes and trace. CBS is optional and unimplemented.|
|30–33|Partial|Operator and structural checks, serial and heuristic routing, bounded ready retention. No scalable proof backend, full future-layer lookahead or universal improvement test.|
|34–36|Complete for restricted model|exact.py, exhaustive.py, solver logs, variable durations, buffer and horizon tests. No parallel optimality or imported constructive bounds|
|37|Complete for bounded proposals|repair.py and test_repair, recorded unresolved cases. Suffix retiming may touch unrelated operations. No optional exact repair.|
|38–41|Complete for synthetic proxies|metrics, timing, sweep and rescore rows. No acceleration, calibration or validated fidelity|
|42|Not started, optional|No noisy state simulation. Operator checks are ideal.|
|43–44|Complete for scoped comparison|Configuration search and Pareto filtering, cross-model tests, no silent translation|
|45|Partial, selected adapter complete|QMAP aware and agnostic executed. Bloqade and ZAC research only. NAKO reuse blocked by unconfirmed compatible artifact.|
|46–49|Complete for panel|Thirteen generators, tiny fixtures, public QMAP, scaling, exact and controlled baselines|
|50–54|Partial|Timing repeats, random variation, reuse, placement and other ablations. No peak memory, fully isolated phase timings, complete factorial sweep or blinded holdout.|
|55–58|Complete for core paths|CLI, manifests, replay, SVG, offline HTML, scrubber, timeline and diagnostic reports. No hosted dashboard.|
|59–61|Complete for release tests|pytest, Hypothesis, mutation checks, QMAP execution, pinned Actions workflow, Ruff|
|62–64|Complete for scoped milestones|Git history, Bell artifacts, 14 phase entries. Optional results and exceptions listed separately|
|65–67|Complete for release report|Development log and linked evidence, technical report and reproduction steps|
|68–71|Reviewed|No paid hardware, novelty assertion or transferred solver claims. Source and limitations documented.|

## Next research tasks

1. Extend the serial panel with nontrivial gap instances, keeping the same home constraints.
2. Diagnose routing failures without changing benchmark machines. Compare verified fallback proposals.
3. Add a second independent hardware adapter only after agreeing on temporal semantics.
4. Use a new evaluation partition after tuning, with isolated timing and memory measurements.

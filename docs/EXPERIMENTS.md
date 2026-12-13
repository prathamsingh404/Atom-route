# Protocol fixed before evaluation

Development includes Bell, GHZ3 and hand mutations, empty and two-atom tests,
and four-wire generator checks. Evaluation is a designed test panel. Algorithms
were developed with knowledge of these circuit families. It is not a blinded
sample of hardware workloads. Keep every failed row. Publish changes to the
protocol separately if the panel influences later decisions.

* Compare all generator families at six wires (increment at five), seed 41.
  Match the same native input and hardware across baseline, heuristic and
  no-reuse. Scale repeated pairs and star interactions at 8,16,32,64,100.
  Three in-process trials for scaling with per-plan 15 second cooperative
  limit. Report the first and subsequent timings. Frontend, planner including
  mandatory replay, second validation and reporting are separate.
* Compare fixed-order serial CP-SAT and serial heuristics with fixed sequential
  storage, one mover, home return. Use CZ-only repeated pairs or chains, no
  parallel rounds. Include a 4-wire stress case and a forced timeout. Only
  calculate (method − optimum)/optimum when the optimum is positive and
  proved. Solver gap uses (incumbent − bound)/incumbent.
* Compare shared lane, geometric and synchronous coupled motion on identical
  CZ workloads. Count direct portability independently of recompilation.
  Run ablations and three seeded placements. Vary speed, gate duration, zone
  size, spacing and transfer duration by recompilation. Rescore cost parameters
  on unchanged schedules. Repair the four negative fixtures versus full
  recompilation. No statistical superiority or device fidelity claim.
* Use all three CZ-only upstream QMAP circuits. Include both external modes
  under the guide machine and the internal heuristic under synthetic geometry.
  Inspect output but keep times and architecture-specific costs separate.
* Report descriptive counts and paired changes. No imputation. Timing includes
  Python overhead and fluctuating host load. No isolated peak-memory estimate.
  A repeat may use warmed imports or caches. Trial zero is not a fresh process.
  Raw results override any rounded table.

## Post-evaluation experiment

Following the 64/100 wire failures, add two rows of via traps at y = 3000 and
7000 nm and explicit vertical access from storage and work. Retain original speed,
clearance, interaction radius, and capacities. Three trials per failed cell under
the same 15 s planning budget. Separate new topology, never pool results. Also
give the unchanged four-wire serial model 60 seconds once. This is exploratory.

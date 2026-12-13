# Research notes, 13 December 2026

Read alongside the matrix for availability, license, method, metrics and
interchange. Dates below are first submissions unless a venue is given.
Unconfirmed artifact rights mean no redistribution. The review covers the
abstracts, linked documentation and selected source, not a replication of
each paper.

* Bluvstein et al., [coherent transport](https://www.nature.com/articles/s41586-022-04592-6)
  (Nature 2022) and [logical processor](https://www.nature.com/articles/s41586-023-06927-3)
  (Nature 2024), and [fault-tolerant architecture](https://www.nature.com/articles/s41586-025-09848-5)
  (Nature 2025) motivate storage, interactions and readout. Optical tweezers
  confine atoms. Static SLM patterns and steered AOD intersections play different
  roles. Coherent rearrangement in experiments does not give a universal speed,
  heating, transfer survival or coherence constant. Rydberg blockade enables
  conditional phases. Global illumination may expose idle atoms. A local CZ
  with exclusion is a deliberately different control assumption.
* Lin, Tan and Cong, [ZAC](https://arxiv.org/abs/2411.11784), HPCA 2025.
  Test retention against immediate return. ZAIR stages need a trajectory model
  before continuous checks. Wang et al., Atomique, ISCA 2024 (matrix), motivates
  interaction counts across several circuit families, without importing its topology.
* Tan, Lin and Cong, [Enola](https://arxiv.org/abs/2405.15095), 2024 preprint,
  compares stages with [OLSQ-DPQA](https://arxiv.org/abs/2306.03487), Tan et al.,
  2023 preprint. Graph coloring alone can violate noncommuting dependencies.
  SMT depth optimality does not imply minimum wall time.
* Huang et al., [DasAtom](https://arxiv.org/abs/2409.03185), 2024 preprint.
  Movement between static subcircuits suggests comparing repeated pairs with chains.
  C. Huang et al., [ZAP](https://doi.org/10.1109/TQE.2026.3696707), TQE 2026.
  Check actual enabled routing strategies when comparing compiler time.
* Satoh and Yoshida, [hub-assisted shuttling](https://arxiv.org/abs/2605.29964),
  May 2026 preprint. Separate routes needing a buffer from routing-free workloads.
  Sun et al., [ARGON](https://arxiv.org/abs/2607.21216), July 2026 preprint.
  Use deterministic lookahead before investigating learned scores.
* Cheng and Liang, [Efficient AOD-Transport Compilation](https://arxiv.org/abs/2611.19994),
  Nov 2026 preprint. NEAT here is unrelated to neuroevolution. Partial progress
  and staggered geometry change the feasible set. Do not transplant numbers.
* Sun et al., [NAKO](https://arxiv.org/abs/2610.39296), Oct 2026 preprint.
  Its movement minimum is conditional on stage optimality. Retain reference
  targets separately from serial ns. Qayyum et al., [NA-MLIR](https://arxiv.org/abs/2612.12096),
  Dec 2026 preprint. Deterministic replay has precedent even with agent generation.
* [Bloqade](https://bloqade.quera.com/) and [Shuttle](https://github.com/QuEraComputing/bloqade-shuttle)
  are upstream SDKs. Keep lane bytecode and native instructions separate.
  [QMAP](https://mqt.readthedocs.io/projects/qmap/en/stable/) installed 3.11.0
  zoned.pyi exposes two compilers, NAViz and machine export. Its superconducting
  mapper and NA state preparation solve different problems.
* [Continuous MAPF](https://doi.org/10.24963/ijcai.2019/6), Andreychuk et al.,
  IJCAI 2019. Conflict-based search can revisit route priorities. A reservation
  heuristic cannot prove infeasibility. Vertex and edge constraints miss crossings.
  [NetworkX](https://networkx.org/documentation/stable/) supplies DAG, coloring,
  matching, flow and positive-cost shortest paths. A* needs admissible estimates
  for shortest-path claims. Min-cost flow and linear assignment omit coupled
  controls. [SciPy](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.linear_sum_assignment.html)
  uses a modified Jonker–Volgenant solver for the assignment problem.
* [CP-SAT](https://developers.google.com/optimization/cp/cp_solver) supports
  integer constraints, Boolean choices and objective bounds. Use finite state
  flow with mutually exclusive actions. A timed-out search leaves a bound at
  best. Pareto dominance compares complete objective vectors only.
* [OpenQASM](https://openqasm.com/), [Qiskit](https://quantum.cloud.ibm.com/docs/en/api/qiskit/qasm2)
  and [QCEC](https://mqt.readthedocs.io/projects/qcec/en/stable/) inform include
  isolation, basis translation and future scalable equivalence. Numerical operator
  checks are reserved for tiny circuits.

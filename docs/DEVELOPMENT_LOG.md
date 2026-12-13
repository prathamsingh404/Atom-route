# Engineering reviews

Each numbered entry follows §65. Source references include the research log and
matrix. Commands use the local Python 3.11 environment. Unless stated otherwise
the review command is python -m pytest -q with staged diff and schedule inspection.
Blanket claims of hardware validity or global optimality are out of scope.

## 0 · Research and environment

Goal and implementation — inspect empty origin, preserve contract, choose
synthetic discrete movement and check the toolchain. Changed AGENTS, master,
roadmap, research matrix and model notes. Used git ls-remote, git clone, py -0p,
uv venv --python 3.11, uv pip install and qiskit.qasm2.loads on a two-wire CX.
The circuit printed correctly. QMAP's installed stub exposes zoned compilation.
No physical trace yet. Inspected the planned Bell order, rotations then two
serial moves then CZ then returns. No calibration or performance assumptions
follow. The matrix rules out a novelty claim. Complete for setup. Proceed to
typed ingestion. Remaining debt includes SDK trajectory semantics.

## 1 · Typed ingestion

Hardware, frontend, core, examples and tests implement §13–20 using Qiskit level 0. Reviewed Bell native sequence, CZ 6 joins predecessors 2 and 5, measurement 10 can otherwise overlap the final rotations. Four tests passed including QASM 3, custom gate, unsupported constructs and Operator equivalence. No physical schedule until phase 2. Independent per-instruction translation avoids hidden routing. Conservative integer travel rounds up by less than one ns. Complete for the stated static subset. Next, bind physical state to hashes.

## 2 · Physical IR and replay

Implemented physical.py, replay.py and test_replay. Five tests passed. Manually inspected hand trace 0–5 ns, atom 0 in flight then at i000, atom 1 held. Simultaneous starts reserve before release, so direct swaps cannot sneak through. Negative source and duplicate occupancy failed as expected. Sweep alone makes no validity claim. Complete for discrete replay, proceed to geometry.

## 3 · Independent acceptance

Geometry, validation and direct fixtures. Nine tests passed. Exact minimum for the diagonal mutation is zero at 4 ns. Inspected hand replay with move resource released at 5. Checked identity and mapped operands against input, no planner imports. Endpoints are inclusive for distance, half-open for capacity. Gate coverage and active CZ exclusion are hard constraints. Complete for discrete profiles. Diagnostic reports stop at first fault to avoid cascading state errors. Proceed to serial routing.

## 4 · Bell vertical slice

Compiler, routing, metrics, SVG and scripts/bell.py. Ten tests passed. Ran python scripts/bell.py. Inspected 16 instructions. CZ 18–22 ns after serial arrival, returns by 32, final bit 1 at 42. Four moves, 40 µm. Qiskit numerical agreement after terminal mapping. Omitted CZ first breaks dependency in Bell and coverage in isolated CZ. Wrong operand order violates exact IR even though CZ is symmetric. Other mutations triggered occupied destination and interior collision. No optimization timing claim. Dijkstra has no completeness guarantee across assignments. Proceed to ready sets.

## 5 · Heuristic scheduling

Placement, parallel and heuristic modules use SciPy assignment and DAG ready sets. Thirteen tests passed. On two movers, manually checked Bell 27 versus 42 ns and GHZ 46 versus 76. A disjoint measurement overlaps rotations on the other wire. Reservations test the stationary tail as well as concurrent legs. Reuse is restricted to ready CZ participants. Selection on already disjoint ready sets is often redundant. Assignment does not certify a joint path, replay remains mandatory. Complete for this heuristic. Proceed to restricted serial references.

## 6 · CP-SAT and independent enumeration

exact.py, exhaustive.py, test_exact and test_exhaustive. Initial full run 14 passed, Bell cross-check failed. Reproduced FEASIBLE 46 with bound 7 at ten seconds versus exhaustive 42. Added redundant weighted arc sum equality for propagation. Reran pytest tests/test_exhaustive.py -q -s. OPTIMAL 42 bound 42 in 0.197 solver seconds. Inspected CZ move starts 0,5,14,19 with gate at 10. Both searches agree on 24, infeasible at 23, and 26 with buffer. Zero budget UNKNOWN. Serial flow compresses idle-free time, not a bound on parallel schedules. Complete for restricted model. Next, lane constraints.

## 7 · Lanes and direct portability

profiles.py, hardware, validation and fixtures. Read Bloqade ArchSpec v2 and validation source paths at e139c7a. Our addressed edges are narrower than its buses and bytecode. Sixteen tests passed. Inspected eight 3 ns legs through b0 and b1, CZ at 12, finish 28. Independent lanes accept a pair that a shared lane rejects. Direct geometric motion fails on missing lane edge. Complete synthetic subset, no SDK interchange claim. Proceed to synchronous AOD.

## 8 · Coupled-beam subset

aod.py, compiler, hardware, validation, test_aod and regenerated hash bindings. Seventeen tests passed. Verified paired load 0, shared-row translation 2–7, unload 7, CZ 9, finish 22. Linear beam differences attain extrema at endpoints. Shared-axis, spacing/order and missing transfer mutations fail. Only occupied mobile intersections in synchronous blocks, exact alignment by construction. Complete for this restricted model. General AOD control remains outside scope. Proceed to repair.

## 9 · Diagnostic repair

repair.py and tests. Twenty tests passed. Bell crossing at 11 ns failed eight proposals including delay because a later source was inconsistent. Exchanging destinations succeeded, moves to i000 and i001 at 8, unchanged span. Missing gate remained unresolved. Restored AOD transfer and split a mover conflict. All selected proposals get complete replay. This is bounded first-fault repair with suffix retiming, no exact repair. Proceed to metrics.

## 10 · Scoring and optimization

metrics, optimize, Bell metrics and tests. Twenty-one tests passed. Inspected gate, transfer, survival, idle and spectator factors on Bell. Idle 38 atom-ns, movement 20 atom-ns, four moves. Null log cost represents zero success. Search compares valid candidates with identical hashes and cost model. Bounded configuration search, no global claim. Complete for synthetic scoring. Proceed to external compilation.

## 11 · External compilation

Inspected QMAP 3.11.0 guide and bindings, ran python -m pytest tests/test_qmap.py and actual agnostic compile. One integration test passed. Manually checked CZ atom0/atom1 in NAViz, 12 legs, 8 load/store participants and one stage. Imported endpoints, mobile state and CZ multiset are partial checks only. Native time defaults differ from guide parameters. Upstream MIT license retained. Complete for selected adapter. No confirmed reusable NAKO artifact found in abstract or targeted search. Proceed with matched workloads and no NAKO target claims.

## 12 · Benchmark panel and profiling

Benchmark, workloads, evidence, corridor, routing, analysis and raw objects. Ran benchmark for development, evaluation with QMAP, followup and cached, then python scripts/analyze.py. Twenty-five tests passed before report work. All 93 valid internal evaluation rows replayed. Thirteen failures, two unknown, six partial, two repaired and two unresolved. Inspected Bell and serial targets. Four-wire CP-SAT unknown at five seconds, optimal 84 with 60 s. Original long diagonals failed. Added a separate exploratory topology. Its 100-wire pairs timed out three times. cProfile on 32 pairs reduced obstacle checks from 607192 to 35298 with graph-local memoization. Followup process had loaded b706688 before the cache edit, tracked changes flagged at seal. Cached rerun has clean revision and 12 valid trials. Topology changes are never counted as repairs. Replayed numerical metrics and NAViz partial checks. Proceed to release, no generality beyond panel.

## 13 · Release audit

Goal and implementation — installable CLI, offline replay, evidence bundles, CI, schemas, guides and technical report. Reviewed the master, README, pinned upstream actions, loaded wheel and emitted Bell trace. Source references and comparison limits appear in EXTERNAL and TECHNICAL_REPORT.

Commands and results — uv lock --check, ruff check src scripts tests, ruff format --check src scripts tests and python -m pytest -q all passed, with 54 formatted Python files and 36 passing tests including QMAP. Built with uv build --wheel and installed with uv pip install into a fresh Python 3.11 environment. Verified import location with python -I. The installed CLI compiled and reproduced the Bell and exact CZ bundles. The final rebuilt wheel reproduced both again. Chromium playback initially opened at the last event because of the HTML range default. Set time to zero and retested forward, backward, 4x playback and pause with no page errors. Exercised compare, optimize, GHZ QASM 3, failing visualization, repair and reproduction.

Independent checks — eight evidence inventories verified, scripts/analyze.py replayed recorded schedules and metrics, no broken local Markdown file links found. Original specification bytes unchanged. Bell still uses 42 synthetic ns, CZ 18–22, two measured outputs. Verified the failed long route was blocked by i001 at 99.969 nm. The profile holds that safety distance fixed. QMAP remains partially checked. Exactness and timing limitations remain explicit.

Decision — release the documented v1 subset. Full coverage and outstanding optional research appear in REQUIREMENTS_TRACEABILITY. Next research action is to generate a broader set of fixed-order serial instances and cross-check short cases by enumeration before tuning reuse.

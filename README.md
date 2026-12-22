# AtomRoute

**Constraint-Verified Compilation, Atom Shuttling and Hardware-Aware Optimization for Neutral-Atom Quantum Computers**

AtomRoute compiles a static quantum circuit into timed movements and gates on a
declared two-dimensional atom array. A separate validator rebuilds the execution
from the initial placement. You can also give it a schedule written by another
tool and ask which instruction fails, which atoms are involved, and when.

The smallest example takes a Bell circuit from OpenQASM through native rotations,
four physical moves, a CZ, and two measurements. The most revealing example is
a small change to that same schedule. Two atoms depart from different traps and
arrive at different traps, yet **their separation reaches zero at 11 ns**.
AtomRoute finds the collision analytically and tests repairs against every later
operation.

[Quick start](#quick-start) · [Four demonstrations](#four-demonstrations) ·
[Results](#what-the-experiments-show) · [CLI](#command-reference) ·
[Technical report](docs/TECHNICAL_REPORT.md) · [Limitations](docs/LIMITATIONS.md)

![Timeline of the independently validated Bell baseline](results/bell/timeline.svg)

*The measured software runs on a CPU. All internal ns, µm and survival figures
come from declared synthetic models. No quantum hardware was accessed.*

## What you can check

|Question|Start here|
|---|---|
|Does the compiler preserve my circuit?|[Logical IR](results/bell/circuit.json), [independent trace](results/bell/validation.json) and [numerical check](results/bell/report.json)|
|Where does an imported movement break a rule?|[Invalid schedule](examples/invalid_schedules/crossing.json) and [diagnostic](results/crossing/report.json)|
|Did a repair introduce a second fault?|[All attempted repairs](results/repaired/report.json) and [accepted output](results/repaired/schedule.json)|
|How close is the heuristic to a known optimum?|[Exact solver evidence](results/exact/solver.json), [exhaustive checks](tests/test_exhaustive.py) and [matched comparison](docs/TECHNICAL_REPORT.md#exact-comparisons)|
|What changes when the machine changes?|[Hardware contract](docs/HARDWARE_MODEL.md) and [portability experiments](docs/TECHNICAL_REPORT.md#portability-diagnostic-repair-and-external-baseline)|
|Can I reproduce the published numbers?|[Raw rows](results/evaluation/rows.json), [manifest](results/evaluation/manifest.json) and [analysis script](scripts/analyze.py)|

## Quick start

Use Python 3.11. The experiments used CPython 3.11.16 on Windows, an AMD Ryzen 7
260 CPU and a project-local environment. All examples below run from the cloned
repository root. No API key, GPU or server is required.

```sh
git clone https://github.com/prathamsingh404/Atom-route.git
cd Atom-route
uv sync --locked --python 3.11 --all-extras
uv run --no-sync atomroute doctor
uv run --no-sync atomroute reproduce results/bell
uv run --no-sync pytest -q
```

The last two commands verify a saved run and execute the test suite. The
external extra installs MQT QMAP. Leave off `--all-extras` for core use or
substitute `--extra dev` for tests and plotting without QMAP.

Activate the environment to use the shorter commands in the rest of this guide.
PowerShell users can run `.\.venv\Scripts\Activate.ps1`. On Linux or macOS
use `source .venv/bin/activate`. Alternatively, prefix commands with
`uv run --no-sync`. For pip, wheel installation and troubleshooting see
[installation](docs/INSTALLATION.md).

**Use a fresh path after `--out` each time.** The CLI refuses to overwrite an
existing run. Omit the option for a timestamped folder under `runs/`.

## Four demonstrations

### 1. Compile and replay a Bell state

```sh
atomroute circuit inspect examples/bell.qasm
atomroute architecture validate architectures/synthetic/bell.json
atomroute compile examples/bell.qasm --arch architectures/synthetic/bell.json --method baseline --out runs/bell
atomroute validate runs/bell/schedule.json --circuit examples/bell.qasm --arch architectures/synthetic/bell.json
atomroute evidence verify runs/bell
atomroute reproduce runs/bell
```

Open `runs/bell/report.html` in a browser. It is an offline file. Use the step
buttons to inspect an arrival, scrub to a CZ, then play the remainder at ¼× or
4×. The physical timeline uses ns. Playback speed only changes the display.
You can also open the [committed HTML report](results/bell/report.html) after
cloning. GitHub displays its source.

The input is short enough to inspect by hand.

```qasm
OPENQASM 2.0;
include "qelib1.inc";
qreg q[2];
creg c[2];
h q[0];
cx q[0],q[1];
measure q[0] -> c[0];
measure q[1] -> c[1];
```

Qiskit translates each instruction independently at optimization level zero,
without a coupling map. The native basis uses RX, RZ and CZ. The circuit
retains the original instruction index, radians, predecessor IDs, global phase
and classical targets. A logical wire stays with the same atom during motion.

|Time in ns|Action in the recorded baseline|
|---|---|
|0–8|Prepare both wires with native rotations|
|8–13|Move atom 0 from s000 to i000|
|13–18|Move atom 1 from s001 to i001|
|18–22|Apply CZ at the eligible interaction pair|
|22–32|Return both atoms to their original storage sites, one at a time|
|32–36|Apply the remaining rotations on wire 1|
|36–42|Measure into classical bits 0 and 1|

The result contains **12 native operations, four moves, 40 µm of aggregate
travel and a 42 ns span**. The validator accepts the trace. The reconstructed
unitary prefix agrees with the input up to global phase, and the measurement
map matches. A heuristic schedule on this one-mover geometry takes 37 ns
because disjoint local gates can overlap.

![Bell layout with storage, interaction sites and used paths](results/bell/layout.svg)

### 2. Detect and repair a collision between endpoints

The parallel fixture permits two movers. During [8,14] ns two diagonal legs
cross, reaching zero separation where the minimum is 100 nm. Run each command
separately. Validation and visualization deliberately exit 1 for this invalid
input.

```sh
atomroute validate examples/invalid_schedules/crossing.json --circuit examples/bell.qasm --arch architectures/synthetic/parallel.json
atomroute visualize examples/invalid_schedules/crossing.json --circuit examples/bell.qasm --arch architectures/synthetic/parallel.json --out runs/crossing
atomroute repair examples/invalid_schedules/crossing.json --circuit examples/bell.qasm --arch architectures/synthetic/parallel.json --policy first --out runs/fixed
atomroute reproduce runs/fixed
```

The diagnostic identifies `MIN_SEPARATION_VIOLATION`, atoms 0 and 1 and
moves m6 and m7. A delay alone fails because a later return starts at the
wrong trap. The ninth proposal exchanges the destinations of the incoming
moves, leaving both return paths consistent. The corrected schedule passes
full replay and numerical comparison. The controller leaves an omitted CZ
unresolved. A physical repair cannot invent missing computation.

Two straight paths can cross geometrically at different times without a
collision. AtomRoute minimizes **relative squared distance over common time**
using rational arithmetic. It also checks stationary atoms, resource overlap,
trap occupancy, spectator exclusion and terminal measurement. See
[validation](docs/VALIDATION.md) for the check order and additional mutants.

### 3. Compare a heuristic with a restricted exact reference

```sh
atomroute compare examples/small.qasm --arch architectures/synthetic/bell.json --serial --methods baseline,heuristic,exact --out runs/compare
atomroute compile examples/small.qasm --arch architectures/synthetic/bell.json --method exact --horizon 24 --seconds 10 --out runs/cz
atomroute reproduce runs/cz
```

For the single-CZ input, the solver returns a 24 ns optimum and a 24 ns lower
bound. A 23 ns horizon is infeasible. The exact model fixes initial storage,
native order, serial execution and final home return. These constraints are
crucial. A faster parallel schedule is outside this comparison.

|CZ workload|Baseline ns|Serial reuse ns|Proved optimum ns|Excess over optimum|
|---|---:|---:|---:|---:|
|Two wires, repeated pair|48|28|28|0%|
|Three wires, repeated chain|112|56|56|0%|
|Four wires, repeated chain|200|84|84|0%|

The four-wire case returned UNKNOWN at five seconds. A separate 60-second
budget produced the proof in about 26.27 solver seconds. These deliberately
small examples favor reuse. They establish agreement on those instances only.
The independent tiny search also covers a forced intermediate trap and
variable-duration legs. Read the [formulation and gap definitions](docs/MATHEMATICAL_MODEL.md).

### 4. Test portability across movement models

```sh
atomroute compile examples/small.qasm --arch architectures/synthetic/ideal.json --out runs/ideal
atomroute portability runs/ideal/schedule.json --arch architectures/synthetic/ideal.json --target architectures/synthetic/lane.json --circuit examples/small.qasm
atomroute compile examples/small.qasm --arch architectures/synthetic/lane.json --out runs/lane
atomroute compile examples/small.qasm --arch architectures/synthetic/aod.json --out runs/aod
```

The portability command first verifies the source schedule. It then checks the
same instructions against the target without changing any geometry or timing.
Direct moves fail on the lane layout because they skip required buffers.
Recompilation can find a different trace.

|Fixture|Behavior|
|---|---|
|[bell](architectures/synthetic/bell.json)|One mover, two storage sites and two interaction sites|
|[zoned](architectures/synthetic/zoned.json)|Four storage sites, two interaction pairs, two movers|
|[ideal](architectures/synthetic/ideal.json)|All ordered trap pairs connected by straight legs|
|[lane](architectures/synthetic/lane.json)|Directed motion through buffers with an exclusive lane and shared bus|
|[aod](architectures/synthetic/aod.json)|Synchronous load, occupied beam intersections, shared row, ordered columns and unload|

On repeated two-wire pairs, the ideal, lane and coupled schedules took 18,
32 and 26 modeled ns respectively. Each traveled 40 µm. Equal distance can
hide very different control and transfer requirements. The AOD subset does
not model arbitrary beam trajectories or unoccupied optical intersections.

## What the experiments show

The [evaluation](results/evaluation/rows.json) records **118 attempts**. There
were 108 internal planning attempts, four repair trials and six external
compilations. Internal outcomes were 93 validated, 13 failed and two unknown.
Two repairs succeeded. All six external runs received partial NAViz checks.
The panels retain the deliberately exhausted budget and an intentionally
incompatible beam-spacing case.

![Schedule duration and path length by circuit family](results/families.png)

Each bar is a ratio to the same circuit's sequential baseline. The 39 family
runs cover GHZ, line, grid, star, QFT, modular increment, three QAOA graphs,
repeated chains, sparse and dense random interactions, and repeated pairs.

* **Reuse helped four families, hurt five and tied four on duration.** On a
  six-wire star it reduced distance from 293.43 to 235.49 µm while raising
  duration from 110 to 134 ns. On the repeated chain it reduced duration
  from 184 to 125 ns.
* **Repair was slower than recompilation on both successful tiny examples.**
  Repair preserves the supplied plan where possible and reports why edits fail.
* **Geometry limited scaling.** Every original 64- and 100-wire trial failed.
  One blocked leg passed 99.969 nm from another atom. A separate exploratory
  topology added explicit buffer rows with the same minimum clearance.
  Three 100-wire repeated-pair attempts then timed out. Profiling motivated
  caching each path's static conflict set. Independent replay remained enabled.

|Buffered topology after caching|Valid runs|Median planner time including first replay|Synthetic span|
|---|---:|---:|---:|
|64 wires, repeated pairs|3/3|0.380 s|31,698 ns|
|64 wires, star|3/3|0.272 s|16,520 ns|
|100 wires, repeated pairs|3/3|0.784 s|78,318 ns|
|100 wires, star|3/3|0.609 s|40,208 ns|

These are workload-specific measurements. The original geometry still has
the documented failures. The [technical report](docs/TECHNICAL_REPORT.md)
includes all 13 families, solver limits, parameter sweeps, external comparisons
and [timing statistics](results/statistics.json).

### Run the experiments

```sh
atomroute benchmark --suite development --out runs/dev
atomroute benchmark --suite evaluation --external --out runs/evaluation
atomroute benchmark --suite cached --out runs/scaling
python scripts/analyze.py
```

The mixed evaluation intentionally exits 1 after saving the evidence. The
analysis script checks the **committed** panels and regenerates the summary
and plot. For the original pre-cache revision, the longer solver run and
artifact extraction see [reproduction](docs/REPRODUCTION.md).

### External compiler boundary

The optional adapter actually executes MQT QMAP 3.11.0 in aware and agnostic
modes on native CZ inputs. It imports movement waypoints, transfer membership
and zone CZ stages from NAViz. It checks endpoint occupancy, mobile state
and the intended CZ multiset on the guide machine. It returns PARTIAL. It
does not infer a device clock or certify continuous paths from that output.

```sh
atomroute qmap benchmarks/third_party/qmap/parallel.qasm --mode aware --out runs/mqt
```

See [raw QMAP output](results/evaluation/parallel-aware.json),
[upstream attribution](benchmarks/third_party/qmap/README.md) and
[interoperability notes](docs/EXTERNAL.md). Bloqade, ZAC and NAKO were studied.
No successful interoperability claim is made for them.

## Command reference

Commands print JSON. Use `atomroute -v COMMAND ...` for detailed output and
`atomroute COMMAND --help` for flags. Exit 0 means the requested check or
compilation succeeded. Exit 1 covers invalid, unresolved, incomplete, partial
or mixed outcomes. Exit 2 indicates a usage, schema or tool error. Cancellation
returns 130.

|Command|Use|
|---|---|
|doctor|Report environment, packages and Git metadata|
|circuit inspect FILE|Print native instructions, dependencies, wire lifetimes and digest|
|architecture inspect FILE, architecture validate FILE|Read model details or check its schema and references|
|compile FILE --arch H|Choose baseline, heuristic or exact, seed, timeout, solver horizon, placement strategy and lookahead|
|compare FILE --arch H|Produce per-method bundles. Use --serial for fixed order and placement|
|validate S --circuit C --arch H|Reconstruct an external schedule without rerouting|
|repair S --circuit C --arch H|Use first, makespan or movement policy, --attempts and --window|
|optimize S --circuit C --arch H|Bounded search over placement and lookahead. Objectives are makespan_ns, distance_um, negative_log_score and transfers|
|portability S --circuit C --arch H --target NEW|Test the exact same instructions on another machine|
|visualize S --circuit C --arch H|Export offline replay and diagnostics, including invalid cases|
|benchmark --suite NAME|Run development, evaluation, followup or cached panels|
|qmap FILE|Run the optional CZ-only external adapter|
|report DIR|Verify inventory and print the saved JSON report|
|evidence verify DIR|Check the unsigned SHA-256 inventory|
|reproduce DIR|Run all replay checks, or select revalidate, metrics, replay or recompile|

### Python example

```python
from qiskit import QuantumCircuit
from atomroute.frontend import lower
from atomroute.hardware import zoned
from atomroute.heuristic import heuristic, Options
from atomroute.validation import validate, semantics
from atomroute.metrics import metrics

qc = QuantumCircuit(3)
qc.h(0)
qc.cx(0, 1)
qc.cx(1, 2)
circuit = lower(qc)
machine = zoned(3, movers=2)
schedule = heuristic(machine, circuit, Options(lookahead=2), seed=41)
report = validate(machine, circuit, schedule, trace=True)
assert report.status == "VALID"
print(semantics(machine, circuit, schedule, qc))
print(metrics(machine, circuit, schedule))
schedule.write("runs/ghz-schedule.json")
```

For file input try `atomroute compile examples/ghz.qasm --arch architectures/synthetic/zoned.json`.
This example uses OpenQASM 3. Runtime control flow, reset, unresolved parameters
and external includes are outside the static frontend.

## What a run contains

|File|Purpose|
|---|---|
|input.qasm, circuit.json|Original bytes and normalized native IR|
|architecture.json, config.json, cost.json|Explicit physical assumptions, compiler decisions and proxy parameters|
|schedule.json|Initial placement, mapping, timed instructions and content bindings|
|validation.json|Decision, diagnostics, resource activity, arrivals and measurement state|
|metrics.json|Movement, concurrency, idle time, utilization and synthetic score factors|
|solver.json|Exact runs include status, bounds, horizon, workers, seed, model size and solver statistics|
|report.json, report.html, layout.svg, timeline.svg|Machine-readable data, offline playback and static drawings|
|manifest.json|Git revision, dependency versions, machine metadata and per-file SHA-256|

A run without a feasible schedule omits schedule-dependent outputs. A hash
inventory detects changes relative to trusted hashes. It does not authenticate
the publisher. The synthetic cost function is a sensitivity tool. It combines
independent operation, transfer, distance, idle and spectator factors. It cannot
estimate experimental quantum-state fidelity without a justified noise model.

## Development and research scope

The independent validator is the acceptance boundary. Physical replay imports
no placement, routing or search code. It verifies the declared linear-motion
model and the exact normalized operation list. For up to eight qubits the
CLI additionally checks numerical unitary equivalence up to global phase.
Larger cases receive structural checks. Measurement targets are checked separately.

The project builds on established compiler research. Deterministic verification,
qubit reuse, architecture-specific IR and exact layout synthesis all have
precedents. No claim of algorithmic priority is made. This release excludes
device submission, arbitrary AOD control, global pulse synthesis, dynamic
circuits and calibrated noise simulation.

|Guide|Contents|
|---|---|
|[Architecture](docs/ARCHITECTURE.md) · [Schemas](architectures/schemas)|Modules, data contracts and search behavior|
|[Mathematics](docs/MATHEMATICAL_MODEL.md) · [Hardware](docs/HARDWARE_MODEL.md)|Units, clearance proof, objective, gap and proxy definitions|
|[Validation](docs/VALIDATION.md) · [Known issues](docs/KNOWN_ISSUES.md)|Check order, counterexamples and expected failures|
|[Related work](docs/RELATED_WORK.md) · [Research log](docs/RESEARCH_LOG.md)|Prior art, sources and comparison boundaries|
|[Experiment design](docs/EXPERIMENTS.md) · [Report](docs/TECHNICAL_REPORT.md)|Methods, denominators, measurements and limitations|
|[Specification](docs/MASTER_SPEC.md) · [Coverage](docs/REQUIREMENTS_TRACEABILITY.md)|Original design, supported subsets and outstanding items|
|[Roadmap](docs/ROADMAP.md) · [Development log](docs/DEVELOPMENT_LOG.md)|Phase decisions, bugs and follow-up work|

See [CONTRIBUTING.md](CONTRIBUTING.md) for the test workflow. Original code is
released under the [MIT license](LICENSE). Third-party fixtures retain their
[upstream license](benchmarks/third_party/qmap/LICENSE). Cite the software with
[CITATION.cff](CITATION.cff) and identify the exact run manifest for any
reported measurement.

## Checking the Bell schedule

The Bell baseline compiled and passed independent schedule validation on the synthetic Bell architecture with four moves and a 42 ns modeled makespan. Reproduce it with the compile and validate commands above. These numbers describe a discrete schedule, not measured device latency.

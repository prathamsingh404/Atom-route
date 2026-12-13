AtomRoute — Complete Codex engineering specification
Repository name: atom-route

Full project title: AtomRoute: Constraint-Verified Compilation, Atom Shuttling and Hardware-Aware Optimization for Neutral-Atom Quantum Computers

Domains: Quantum computing, compiler engineering, operations research, computational physics, graph algorithms, constraint programming and hardware-aware optimization.

Like SiliconProof, this project should become a serious research engineering system with real experimental evidence, rather than another implementation of an existing quantum computing paper.

However, AtomRoute presents a fundamentally different engineering challenge. Instead of verifying digital hardware, you will be developing software that translates abstract quantum algorithms into physically constrained operations involving the movement, positioning and interaction of individual atoms.

1. Research findings and updated project direction
Before writing the master prompt, I investigated the current neutral-atom compiler ecosystem. Several developments from 2026 are especially important because they overlap with our original proposal.
Research or technology	Contribution
ZAC — HPCA 2025	Reuse-aware compilation for zoned neutral-atom architectures
Atomique	Compilation for dynamically reconfigurable atom arrays
Enola	Atom placement and parallel gate scheduling
DasAtom	Movement-aware quantum circuit routing
ZAP — May 2026	Architecture and compiler co-design for fast compilation
Hub-assisted shuttling — May 2026	Application-specific layouts and intermediate routing locations
ARGON — July 2026	Graph neural network-assisted neutral-atom compilation
NEAT — November 2026	Efficient AOD transport compilation
Bloqade Lanes	Fixed-lane architecture compilation and bytecode validation
MQT QMAP	Routing-aware and routing-agnostic zoned compilation
Neutral-Atom MLIR — December 7, 2026	Architecture-specific IR and deterministic verification of agentic shuttling


vast.cs.ucla.edu+7
The particularly important discovery: QuEra's Bloqade Lanes
QuEra already provides an open-source compiler infrastructure that translates quantum circuits into fixed-lane atom movement instructions. Its architecture specification describes zones, physical locations, transport paths and hardware connectivity. It also includes a bytecode validation framework.

This means we should not claim that AtomRoute invents neutral-atom schedule validation or hardware-aware compilation.

Instead, AtomRoute should focus on:
- Independently validating schedules across explicitly defined hardware models.
- Computing optimal or bounded-optimal reference schedules for small instances.
- Comparing scalable routing heuristics against exact solutions.
- Detecting violations that simplified movement models overlook.
- Repairing invalid schedules where possible.
- Measuring performance differences between arbitrary-motion and fixed-lane architectures.
- Producing portable, independently reproducible compilation evidence.
QuEra's own technical discussion compares fixed-lane compilation with ZAC's more flexible movement abstraction. That distinction creates an interesting engineering and evaluation direction for AtomRoute. 
Bloqade Blog+2


These are proposed contributions that must be checked against the latest literature, not established claims of research novelty.

2. What AtomRoute will actually do
Quantum circuit input
OpenQASM 2/3 · Qiskit circuits

Circuit lowering and intermediate representation
Native gates · Dependency DAG · Logical qubit lifetimes

Hardware model
Zones, traps, AODs, paths and calibration assumptions

Compiler
Placement, routing and gate scheduling



Exact solver
CP-SAT / SMT reference solutions for small circuits

Heuristic solver
Scalable placement and movement optimization



Independent schedule validator
Geometry · Resources · Dependencies · Gate legality · Mapping consistency

Execution emulator and cost model
Movement distance · Makespan · Parallelism · Estimated survival and fidelity

Validated physical schedule
Machine-readable instructions, diagnostics, animation and reproducible benchmark evidence

The most important distinction is that the optimizer must not determine whether its own schedule is valid. An independent validator should inspect the generated instructions and reconstruct the physical execution from the beginning.

This is the architectural principle that worked well in SiliconProof, now applied to neutral-atom quantum compilation.
A conceptual demonstration
Atom shuttling simulator — conceptual preview



 Previous
Next 
Illustrative only. The actual compiler must validate trajectory clearance, AOD constraints, loading/unloading and spectator-atom interactions before accepting a movement schedule.

3. One additional research opportunity worth targeting
An October 2026 paper, NAKO: A Benchmarking Framework for Evaluating and Diagnosing Neutral-Atom Quantum Compilers, introduces benchmarks with constructively established optimal resource targets and uses them to diagnose compiler bottlenecks.

This is particularly relevant to AtomRoute's planned exact-versus-heuristic comparison. Codex should study and, where feasible, integrate NAKO rather than independently recreate its entire benchmarking methodology. 
arxiv.org+1


I would concentrate AtomRoute's initial research contribution around three connected capabilities:
Capability	Engineering value
Cross-architecture schedule verification	Identify whether instructions remain legal under a specific movement and control model
Exact optimization and optimality-gap analysis	Establish how far practical heuristics are from small-instance optimal solutions
Constraint-aware schedule repair	Diagnose and correct invalid or inefficient physical schedules without changing the intended quantum computation

An important decision: do not make AtomRoute dependent on an LLM. Unlike SiliconProof, the central challenge here is mathematical optimization, geometric reasoning and compiler correctness. AI-assisted optimization can be investigated later, but the foundational compiler should be deterministic and independently testable.

4. Master prompt for Codex
Copy the entire specification below into Codex after creating the repository. It includes the research instructions, implementation architecture, mathematical models, algorithms, hardware abstractions, tests, benchmarking requirements and continuous engineering review protocol.
AtomRoute
Master Research Engineering Specification and Implementation Roadmap

0. Your role
Act as a senior quantum systems research engineer with multidisciplinary expertise in:
- Quantum computing and quantum information theory.
- Neutral-atom quantum hardware.
- Rydberg-mediated quantum gates.
- Optical tweezers and acousto-optic deflectors.
- Quantum circuit compilation.
- Compiler intermediate representations.
- Graph theory and graph algorithms.
- Computational geometry.
- Combinatorial optimization.
- Constraint programming.
- SAT and SMT solving.
- Multi-agent pathfinding.
- Scheduling and resource allocation.
- Numerical simulation.
- Quantum circuit equivalence checking.
- Python and systems software engineering.
- Scientific benchmarking and reproducible research.
Your responsibility is to research, architect, implement, test and document an open-source quantum compiler engineering project called AtomRoute.

Treat this as a serious research engineering system intended for technically experienced researchers and software engineers working at organizations such as QuEra, Pasqal, Atom Computing, Infleqtion, Quantinuum, NVIDIA Quantum and academic quantum architecture laboratories.

Do not treat this project as a college assignment, visualization demo, Qiskit wrapper, generic quantum transpiler or superficial reproduction of an existing research paper.

Build an independently useful engineering system grounded in established research.

Do not claim algorithmic novelty without adequate literature review and experimental evidence.

1. Project identity
Project name: AtomRoute

Repository name: atom-route

Python package: atomroute

Command-line interface: atomroute

Full title:

AtomRoute: Constraint-Verified Compilation, Atom Shuttling and Hardware-Aware Optimization for Neutral-Atom Quantum Computers

Suggested GitHub description:
A hardware-aware neutral-atom quantum compiler with independent schedule validation, exact and heuristic routing, constraint-aware schedule repair, and reproducible physical execution analysis.

Primary technical domains:
- Quantum architecture.
- Quantum compiler engineering.
- Neutral-atom shuttling.
- Constraint optimization.
- Computational geometry.
- Quantum program verification.

2. Mandatory autonomous development protocol
These instructions apply throughout the entire development lifecycle.
2.1 Incremental development
Do not attempt to implement the entire project in one giant coding session.

Divide development into small, independently testable milestones.

Every meaningful milestone must include:
1. Research.
2. Problem formulation.
3. Implementation planning.
4. Minimal implementation.
5. Unit testing.
6. Integration testing.
7. Correctness analysis.
8. Performance analysis where relevant.
9. Code review.
10. Documentation.
11. Decision about whether to proceed.
Avoid generating hundreds of source files before validating the foundational architecture.

Create a working vertical slice first.
2.2 Mandatory engineering reflection checkpoints
After every three to five meaningful implementation tasks, or after completing a major subsystem, stop adding new features and conduct an engineering review.

A break means switching from implementation to research, testing and critical reflection. Do not introduce artificial sleep commands.

During every checkpoint:
- Re-read the original master specification.
- Read AGENTS.md.
- Review the current roadmap.
- Examine the actual Git diff.
- Review recently created source files.
- Run relevant tests.
- Inspect real compiler outputs.
- Manually inspect at least one generated schedule.
- Check mathematical assumptions.
- Check whether the implementation matches the selected hardware abstraction.
- Identify edge cases that remain untested.
- Check whether the optimizer can accidentally bypass validation.
- Check whether recent changes introduced incorrect performance measurements.
- Identify unnecessary architectural complexity.
- Research unresolved technical questions using authoritative sources.
- Fix discovered problems before continuing.
Never continue building new subsystems on top of fundamentally incorrect routing or verification logic.
2.3 Continuous research
Whenever encountering an unfamiliar concept, unsupported compiler API, questionable hardware parameter, unexplained optimization result or geometric inconsistency:
1. Search official documentation.
2. Inspect upstream implementations.
3. Read relevant papers.
4. Examine available benchmark methodology.
5. Create a small controlled experiment.
6. Record findings.
7. Revise the design if necessary.
Do not blindly trust assumptions based on memory.

Do not invent APIs, hardware capabilities, paper results or benchmark scores.

When internet access is unavailable, use locally available sources and explicitly document the limitation.
2.4 Persistent development memory
Create and maintain:
- AGENTS.md
- docs/MASTER_SPEC.md
- docs/ROADMAP.md
- docs/ARCHITECTURE.md
- docs/RESEARCH_LOG.md
- docs/RELATED_WORK.md
- docs/DEVELOPMENT_LOG.md
- docs/DECISIONS.md
- docs/MATHEMATICAL_MODEL.md
- docs/HARDWARE_MODEL.md
- docs/VALIDATION.md
- docs/EXPERIMENTS.md
- docs/KNOWN_ISSUES.md
- docs/LIMITATIONS.md
- docs/REQUIREMENTS_TRACEABILITY.md
Store this entire specification in docs/MASTER_SPEC.md.

Keep AGENTS.md concise and persistent.

It should instruct future development sessions to:
- Read the master specification.
- Inspect the current repository.
- Preserve the validation boundary.
- Never fabricate results.
- Run tests before completing a milestone.
- Continue from the documented next step.
Maintain DEVELOPMENT_LOG.md with:
- Completed tasks.
- Files changed.
- Commands executed.
- Tests executed.
- Experimental results.
- Failed experiments.
- Bugs discovered.
- Research findings.
- Design decisions.
- Remaining work.
- Exact next action.
Before starting each subsequent Codex session, inspect these documents and verify the current implementation.
2.5 Definition of done
A feature is complete only if:
- Its code exists.
- Its mathematical assumptions are documented.
- Its supported scope is documented.
- Its relevant tests have executed successfully.
- Its failure modes are handled.
- Its output has been independently validated where applicable.
- Its limitations are recorded.
- It has passed a milestone review.
Do not describe a feature as complete merely because a class, interface or placeholder file exists.
2.6 Handling blockers
If a library, baseline compiler or external tool cannot be installed:
- Record the exact failure.
- Consult official documentation.
- Attempt reasonable supported alternatives.
- Continue independently useful work.
- Mark the blocked integration accurately.
Do not repeatedly attempt the same failing installation indefinitely.

Do not substitute fabricated benchmark data or mock results for an unavailable external compiler.

3. Scientific and engineering problem
Conventional quantum circuit compilation typically maps logical qubits onto physical qubits connected through a coupling graph.

Neutral-atom architectures introduce additional degrees of freedom.

Depending on the architecture:
- Atoms can occupy optical trapping sites.
- Atoms can be physically transported.
- Logical connectivity can change during execution.
- Entangling operations may occur in specialized interaction zones.
- Storage zones can reduce exposure to entangling illumination.
- Measurement may occur in separate readout zones.
- Movements can be coupled through shared transport controls.
- Multiple atoms may move simultaneously.
- Physical movement can introduce loss, heating, errors and latency.
- Global illumination may affect spectator atoms.
- Hardware constraints may prevent otherwise geometrically plausible movements.
Therefore, circuit compilation is not simply a graph-mapping problem.

It becomes a joint optimization problem involving:
- Logical gate dependencies.
- Initial qubit placement.
- Atom-to-trap assignment.
- Gate scheduling.
- Atom transport.
- Zone capacity.
- Transport resource availability.
- Collision avoidance.
- AOD row and column ordering.
- Interaction geometry.
- Crosstalk.
- Spectator exposure.
- Execution duration.
- Hardware error assumptions.
AtomRoute must explicitly model these concerns.

4. Project objectives
4.1 Primary objective
Develop a compiler that converts supported quantum circuits into validated physical schedules for explicitly specified neutral-atom hardware abstractions.

The pipeline must:
1. Import a quantum circuit.
2. Normalize and lower its gates.
3. Construct a dependency graph.
4. Load and validate a hardware description.
5. Establish logical-to-atom mapping.
6. Select an initial atom placement.
7. Identify executable gate groups.
8. Assign atoms to interaction sites.
9. Plan required transport operations.
10. Schedule transport and gate operations.
11. Independently validate the schedule.
12. Verify logical operation preservation.
13. Calculate modeled execution metrics.
14. Optimize valid schedules.
15. Export reproducible compilation artifacts.
4.2 Secondary objective
Develop a standalone schedule-validation tool.

Users must be able to import a schedule produced externally, provide its corresponding circuit and architecture, and inspect whether the schedule satisfies AtomRoute's supported constraints.

This tool must remain useful independently of AtomRoute's compiler.
4.3 Research objective
Investigate:
- How far scalable heuristics are from exact small-instance solutions.
- Which physical constraints introduce the largest compilation overhead.
- When qubit reuse reduces transport cost.
- How fixed-lane restrictions affect scheduling.
- Whether bounded local schedule repair improves existing solutions.
- How different hardware cost assumptions change optimization decisions.
- Which circuit structures benefit from movement-aware compilation.
These are open experimental questions, not predetermined conclusions.

5. Scope and non-goals
5.1 Initial supported scope
Begin with:
- Two-dimensional atom arrays.
- Digital gate-model quantum computation.
- Distinguishable logical atom identities.
- Static circuit structure.
- Single-qubit gates.
- Controlled-Z entangling gates.
- Terminal measurement.
- Fixed initial atom count.
- Deterministic motion planning.
- Explicitly defined storage and interaction zones.
- Small discrete hardware configurations.
- Configurable transport durations.
- Idealized and fixed-lane transport models.
5.2 Initial non-goals
Do not initially attempt:
- Full analog Hamiltonian programming.
- Exact laser pulse optimization.
- Experimental atomic physics simulation.
- Complete optical control-system emulation.
- Real-time feedback from actual quantum hardware.
- Arbitrary three-dimensional atom arrangements.
- Mid-circuit measurement and dynamic feed-forward.
- General atom loss recovery.
- Full fault-tolerant logical quantum compilation.
- Arbitrary quantum error correction protocols.
- Industrial hardware control.
- Proprietary QuEra or Pasqal hardware interfaces.
- Automatic submission to paid quantum hardware.
- Training large neural networks.
- Full MLIR integration before the core IR is stable.
These may become future extensions.

Do not pretend that they are supported in the first release.

6. Target development hardware
The primary developer machine is approximately:
- Windows 11.
- AMD Ryzen 7 260.
- NVIDIA RTX 5050 Laptop GPU.
- 8 GB dedicated VRAM.
- 24 GB DDR5 system memory.
The compiler should primarily execute on the CPU.

Do not introduce a CUDA dependency unless a meaningful experiment demonstrates its benefit.
6.1 Initial execution targets
Treat these as development targets, not guaranteed performance claims:
- Exact optimization: approximately 2–8 qubits and small gate counts.
- Small statevector equivalence experiments: approximately 2–12 qubits.
- Heuristic compilation: gradually scale from 8 to 100+ qubits.
- Larger workloads: use configurable budgets and report failures honestly.
Exact solver feasibility depends on hardware size, routing constraints, circuit structure and scheduling horizon—not only qubit count.
6.2 Environment
Prefer Linux or WSL2 for development if dependencies require it.

Select Python 3.11 or 3.12 after verifying compatibility with Qiskit, OR-Tools, MQT and other dependencies.

Pin tested versions.

Do not automatically modify system-wide configuration, remove existing packages or incur cloud-computing costs.

7. Mandatory preliminary research
Conduct a targeted literature review before implementing the core compiler.
7.1 Neutral-atom architecture
Study:
- Optical tweezer arrays.
- Spatial light modulators.
- Acousto-optic deflectors.
- AOD row and column control.
- Dynamic atom rearrangement.
- Rydberg blockade.
- Controlled-phase gates.
- Global versus local illumination.
- Atom transfer between trapping mechanisms.
- Atom loss.
- Motional heating.
- Coherence during transport.
- Storage, entanglement and readout zones.
- Spectator-atom effects.
- Experimental fault-tolerant neutral-atom architectures.
Clearly distinguish experimentally demonstrated hardware properties from assumptions adopted by individual compiler papers.
7.2 Required compiler research
Investigate at least:
ZAC
Reuse-Aware Compilation for Zoned Quantum Architectures Based on Neutral Atoms.

https://arxiv.org/abs/2411.11784

https://github.com/UCLA-VAST/ZAC

Study:
- Zoned architecture abstraction.
- Qubit reuse.
- Placement.
- Gate grouping.
- Movement reduction.
- Evaluation methodology.
- Output instruction representation.
Atomique
A Quantum Compiler for Reconfigurable Neutral Atom Arrays.

https://hanlab.mit.edu/projects/atomique

Study:
- Reconfigurable atom arrays.
- Placement and mapping strategies.
- Parallel movement.
- Architecture-specific restrictions.
Enola
Investigate the original publication and maintained artifact.

Study:
- Graph-based gate grouping.
- Edge-coloring-related scheduling.
- Atom placement.
- Parallel transport code generation.
DasAtom
https://arxiv.org/abs/2409.03185

Study:
- Divide-and-shuttle compilation.
- Circuit partitioning.
- Routing strategies.
- Architectural assumptions.
OLSQ-DPQA
https://arxiv.org/abs/2306.03487

Study:
- Exact optimization for dynamically programmable arrays.
- Constraint modeling.
- Optimality scope.
- Scalability limitations.
ZAP
https://github.com/BAQIS-Quantum/neutral-atom-compilation

Study:
- Architecture and compiler co-design.
- Deterministic placement.
- Crosstalk-aware scheduling.
- Compilation runtime.
- Comparison methodology.
Hub-assisted shuttling
https://arxiv.org/abs/2605.29964

Study:
- Application-specific layout.
- Intermediate routing traps.
- Layout and transport co-optimization.
ARGON
https://arxiv.org/abs/2607.21216

Study:
- Graph-based learned compilation decisions.
- Placement optimization.
- Physical routing.
- Comparison between learned and deterministic approaches.
NEAT
https://arxiv.org/abs/2611.19994

Study:
- AOD transport efficiency.
- Gate parallelism.
- Transport constraints.
- Staggered trap geometry.
- Common hardware-model evaluation.
Check for other unrelated projects using the same NEAT acronym.
NAKO
https://arxiv.org/abs/2610.39296

Study:
- Controlled benchmark construction.
- Resource-optimal reference schedules.
- Diagnosis of compiler inefficiency.
- Constructive lower bounds.
- Validation methodology.
Reuse available artifacts where appropriate and licensed.
Verifiable Agentic Shuttling-Based Quantum Compiler
https://arxiv.org/abs/2612.12096

Study:
- Neutral-Atom MLIR.
- Deterministic schedule verification.
- Logical and physical constraints.
- Comparison against existing neutral-atom compilers.
This recent research overlaps with several original project ideas. Do not claim novelty for deterministic validation or architecture-specific IR alone.
7.3 Existing SDKs
Study QuEra's Bloqade ecosystem:

https://github.com/QuEraComputing/bloqade-lanes

https://github.com/QuEraComputing/bloqade-shuttle

https://bloqade.quera.com/

Investigate:
- ArchSpec.
- Fixed-lane architectures.
- Zone and trap addressing.
- Transport paths.
- Physical compiler pipeline.
- Bytecode.
- Existing validation APIs.
- Simulator capabilities.
Study MQT QMAP:

https://github.com/munich-quantum-toolkit/qmap

https://mqt.readthedocs.io/projects/qmap/en/stable/

Investigate:
- Zoned neutral-atom compilation.
- Routing-aware compilation.
- Routing-agnostic compilation.
- Native gate requirements.
- Architecture specification.
- Schedule output.
- Visualization support.
Do not assume APIs from one release remain available in another.
7.4 Mathematical foundations
Research:
- Directed acyclic graphs.
- Topological sorting.
- Graph coloring.
- Edge coloring.
- Conflict graphs.
- Maximum matching.
- Weighted bipartite matching.
- Hungarian assignment algorithm.
- Minimum-cost flow.
- Shortest-path algorithms.
- A* search.
- Multi-agent pathfinding.
- Conflict-based search.
- Space-time reservation tables.
- Constraint programming.
- Boolean satisfiability.
- SMT solving.
- Disjunctive scheduling.
- Time-expanded networks.
- Integer optimization.
- Pareto optimization.
- Branch and bound.
- Computational geometry.
- Continuous trajectory intersection.
7.5 Research deliverables
Maintain docs/RESEARCH_LOG.md.

For every important source record:
- Title.
- Authors.
- Date.
- Venue or preprint status.
- Source URL.
- Implementation availability.
- License.
- Hardware model.
- Main algorithms.
- Reported metrics.
- Experimental methodology.
- Known limitations.
- Overlap with AtomRoute.
- Integration opportunities.
Create a comparative matrix in docs/RELATED_WORK.md.

Compare at least:
- Native circuit support.
- Architecture abstraction.
- Placement algorithm.
- Transport model.
- Gate scheduling.
- Continuous collision checks.
- Exact optimization.
- Independent validation.
- Cost modeling.
- Schedule interchange.
- Reproducibility.
Explicitly investigate the overlap between AtomRoute and recent work.

Do not claim the project solves an unaddressed research problem merely because an initial search found no identical repository.

8. Technology stack
8.1 Core language
Use Python for the first implementation.

Python is appropriate for:
- Circuit manipulation.
- Compiler orchestration.
- Graph algorithms.
- Optimization model construction.
- Scientific experimentation.
- Benchmarking.
- Visualization.
Introduce Rust or C++ only if profiling identifies a meaningful computational bottleneck.

Do not use multiple programming languages solely to make the repository appear advanced.
8.2 Suggested dependencies
Evaluate:
- Qiskit: circuit representation and gate lowering.
- qiskit-qasm3-import: supported OpenQASM 3 ingestion.
- Pydantic: schemas and validation.
- NetworkX: graph algorithms.
- OR-Tools: CP-SAT optimization.
- SciPy: assignment and numerical utilities.
- NumPy: geometry and numerical analysis.
- Typer or argparse: CLI.
- Rich: terminal output.
- pytest: testing.
- Hypothesis: property-based testing.
- Matplotlib: scientific plots.
- Z3: optional alternative constraint backend.
- Qiskit Aer: optional small-circuit noise experiments.
- MQT QCEC: optional circuit equivalence backend.
- MQT QMAP: external comparison.
- Bloqade Lanes: interoperability and external validation.
Select the minimum dependency set required for each milestone.

Use optional installation extras for large or experimental dependencies.
8.3 Packaging
Use pyproject.toml.

Provide:
- Installable Python package.
- Pinned experimental environment.
- Optional dependency groups.
- CLI entry point.
- Test configuration.
- Formatting and linting configuration.
Prefer a simple environment workflow.

9. High-level system architecture
Conceptual pipeline:
Quantum circuit
      |
      v
Circuit frontend
      |
      v
Native logical IR
      |
      v
Dependency analysis
      |
      v
Initial placement
      |
      v
Gate grouping
      |
      v
Interaction-site assignment
      |
      v
Transport planning
      |
      v
Physical scheduling
      |
      v
Independent validation
      |
      +---- invalid ----> diagnostics / repair
      |
      v
Logical semantic validation
      |
      v
Execution cost analysis
      |
      v
Optimization
      |
      v
Export and reproducibility evidence
Core subsystems:
1. Circuit frontend.
2. Logical intermediate representation.
3. Hardware architecture model.
4. Atom-state model.
5. Dependency engine.
6. Placement engine.
7. Gate scheduler.
8. Transport planner.
9. Physical schedule IR.
10. Exact optimizer.
11. Heuristic optimizer.
12. Independent validator.
13. Schedule repair engine.
14. Logical semantics verifier.
15. Execution emulator.
16. Noise and cost model.
17. Benchmark runner.
18. External compiler adapters.
19. Reporting and evidence infrastructure.
20. Visualization.
Keep these responsibilities separated without overengineering the project.

10. Proposed repository architecture
Use the following as a target structure.

Create files incrementally as functionality is implemented.
atom-route/
|
|-- AGENTS.md
|-- README.md
|-- LICENSE
|-- CITATION.cff
|-- CONTRIBUTING.md
|-- pyproject.toml
|-- .gitignore
|
|-- src/
|   `-- atomroute/
|       |-- __init__.py
|       |-- cli.py
|       |-- config.py
|       |-- errors.py
|       |
|       |-- core/
|       |   |-- ids.py
|       |   |-- units.py
|       |   |-- models.py
|       |   |-- statuses.py
|       |   `-- artifacts.py
|       |
|       |-- frontend/
|       |   |-- qasm.py
|       |   |-- qiskit_adapter.py
|       |   |-- lowering.py
|       |   `-- capabilities.py
|       |
|       |-- ir/
|       |   |-- circuit.py
|       |   |-- dependency.py
|       |   |-- physical.py
|       |   |-- serialization.py
|       |   `-- transformations.py
|       |
|       |-- hardware/
|       |   |-- architecture.py
|       |   |-- traps.py
|       |   |-- zones.py
|       |   |-- transport.py
|       |   |-- controls.py
|       |   |-- calibration.py
|       |   `-- loader.py
|       |
|       |-- geometry/
|       |   |-- coordinates.py
|       |   |-- distance.py
|       |   |-- trajectory.py
|       |   |-- collision.py
|       |   `-- spatial_index.py
|       |
|       |-- placement/
|       |   |-- baseline.py
|       |   |-- interaction_graph.py
|       |   |-- assignment.py
|       |   `-- lookahead.py
|       |
|       |-- scheduling/
|       |   |-- ready_queue.py
|       |   |-- gate_groups.py
|       |   |-- conflict_graph.py
|       |   |-- resources.py
|       |   `-- scheduler.py
|       |
|       |-- routing/
|       |   |-- graph.py
|       |   |-- shortest_path.py
|       |   |-- reservations.py
|       |   |-- prioritized.py
|       |   |-- lane_router.py
|       |   `-- aod_router.py
|       |
|       |-- exact/
|       |   |-- formulation.py
|       |   |-- cp_sat.py
|       |   |-- bounds.py
|       |   |-- exhaustive.py
|       |   `-- extraction.py
|       |
|       |-- compiler/
|       |   |-- baseline.py
|       |   |-- heuristic.py
|       |   |-- exact.py
|       |   `-- pipeline.py
|       |
|       |-- validation/
|       |   |-- validator.py
|       |   |-- occupancy.py
|       |   |-- dependencies.py
|       |   |-- resources.py
|       |   |-- trajectories.py
|       |   |-- gates.py
|       |   |-- aod.py
|       |   |-- semantics.py
|       |   `-- diagnostics.py
|       |
|       |-- repair/
|       |   |-- diagnostics.py
|       |   |-- reschedule.py
|       |   |-- reroute.py
|       |   `-- controller.py
|       |
|       |-- simulation/
|       |   |-- state.py
|       |   |-- events.py
|       |   |-- emulator.py
|       |   `-- quantum.py
|       |
|       |-- cost/
|       |   |-- timing.py
|       |   |-- movement.py
|       |   |-- survival.py
|       |   |-- fidelity.py
|       |   |-- uncertainty.py
|       |   `-- metrics.py
|       |
|       |-- optimization/
|       |   |-- objectives.py
|       |   |-- reuse.py
|       |   |-- local_search.py
|       |   |-- pareto.py
|       |   `-- controller.py
|       |
|       |-- adapters/
|       |   |-- base.py
|       |   |-- zac.py
|       |   |-- mqt.py
|       |   |-- bloqade.py
|       |   `-- nakо.py
|       |
|       |-- benchmarks/
|       |   |-- registry.py
|       |   |-- generators.py
|       |   |-- runner.py
|       |   `-- analysis.py
|       |
|       `-- reporting/
|           |-- manifest.py
|           |-- report.py
|           |-- plotting.py
|           `-- visualization.py
|
|-- architectures/
|   |-- synthetic/
|   |-- literature/
|   `-- schemas/
|
|-- examples/
|   |-- circuits/
|   |-- schedules/
|   `-- invalid_schedules/
|
|-- benchmarks/
|   |-- development/
|   |-- evaluation/
|   |-- manifests/
|   `-- third_party/
|
|-- experiments/
|   |-- configs/
|   |-- scripts/
|   `-- analysis/
|
|-- tests/
|   |-- unit/
|   |-- integration/
|   |-- end_to_end/
|   |-- regression/
|   `-- fixtures/
|
|-- scripts/
|-- docs/
|-- results/
|-- runs/
`-- .github/workflows/
Use ASCII filenames throughout the actual repository, including adapter module names.

Do not generate empty packages solely to match this directory tree.

Prefer fewer, coherent modules until complexity justifies further separation.

11. Core terminology and invariants
Establish precise definitions early.
Logical qubit
An abstract qubit referenced by the input quantum circuit.
Atom identity
A persistent identifier for a physical atom carrying a logical quantum state.
Trap
A physical location where an atom can be held.
Zone
A region of traps with specific supported operations.
Placement
An assignment of atoms to traps.
Transport operation
An instruction changing an atom's physical position or trapping mechanism.
Gate operation
An instruction applying a quantum operation to one or more logical states.
Schedule
A timed collection of transport, gate, transfer, waiting and measurement operations.
Mapping
A relationship between logical qubits and atom identities.

Moving an atom changes its physical location.

Moving an atom does not automatically exchange the logical states of two atoms.

A SWAP gate and physically transporting atoms are not semantically interchangeable.
Required invariants
- Each live logical qubit has exactly one valid atom identity.
- Each live atom occupies a valid physical state.
- A trap cannot contain multiple atoms unless explicitly supported by a future model.
- A moving atom must have a defined trajectory.
- An atom cannot execute incompatible simultaneous operations.
- Every required logical gate must be implemented.
- No unintended logical operation may be introduced.
- Physical resource capacities must be respected.
- Validation must depend on the architecture specification, not compiler self-reported success.

12. Units and numerical representation
Avoid mixing physical and computational units.

Define canonical units.

Recommended:
- Coordinates: integer nanometers where practical.
- Time: integer nanoseconds or discrete ticks.
- Gate parameters: radians.
- Probabilities: dimensionless values between zero and one.
- Distances: convert explicitly to micrometers for reporting.
Every architecture must specify its units.
12.1 Integer optimization
CP-SAT uses integer-valued constraints.

When discretizing time or geometry:
- Document scale factors.
- Explain rounding.
- Bound approximation error.
- Prevent integer overflow.
- Use conservative rounding for minimum-clearance constraints.
- Use conservative rounding for operation duration constraints.
Do not let discretization silently make invalid schedules appear valid.
12.2 Geometry tolerances
Define:
- Position tolerance.
- Transfer-alignment tolerance.
- Distance-comparison tolerance.
- Time-comparison tolerance.
Use consistent tolerances.

Do not use arbitrary floating-point epsilon values without documenting their meaning.

For exact comparisons involving squared integer distances, prefer integer or rational arithmetic where feasible.

13. Hardware architecture schema
Create a versioned machine-readable architecture representation.

JSON is sufficient initially.

YAML support may be added if useful.

The architecture should contain:
- Schema version.
- Architecture identifier.
- Description.
- Geometry units.
- Time units.
- Coordinate system.
- Traps.
- Zones.
- Transport model.
- Transport paths.
- Resource capacities.
- Native gate set.
- Gate duration rules.
- Interaction constraints.
- Spectator constraints.
- Measurement capabilities.
- Calibration assumptions.
- Provenance.
- Supported validation profile.
13.1 Example synthetic architecture
Use an illustrative configuration conceptually similar to:
{
  "schema_version": 1,
  "architecture_id": "synthetic_zoned_v1",
  "units": {
    "distance": "nm",
    "time": "ns"
  },
  "zones": [
    {
      "id": "storage",
      "type": "storage",
      "allowed_operations": ["hold", "load", "move"]
    },
    {
      "id": "interaction",
      "type": "entanglement",
      "allowed_operations": ["hold", "move", "cz", "rz", "rx"]
    },
    {
      "id": "readout",
      "type": "readout",
      "allowed_operations": ["hold", "measure"]
    }
  ],
  "transport": {
    "model": "independent_discrete_paths",
    "max_concurrent_moves": 1
  },
  "provenance": {
    "type": "synthetic",
    "description": "Development fixture, not commercial hardware calibration"
  }
}
This example intentionally omits trap coordinates and required resource fields. Define the complete schema during implementation.

Do not describe synthetic parameters as actual QuEra specifications.

14. Trap representation
Each trap should include:
- Unique identifier.
- Coordinates.
- Zone identifier.
- Trap type.
- Availability.
- Supported operations.
- Transport connectivity.
- Associated control resource where applicable.
- Optional calibration information.
Possible trap types:
- Static SLM trap.
- Mobile AOD-associated trap.
- Intermediate transfer location.
- Readout location.
- Synthetic abstract trap.
Do not conflate a static trapping site with an AOD beam intersection.
14.1 Occupancy
Represent occupancy explicitly.

At any relevant time:
occupancy[trap_id] = atom_id or empty
An empty trap is not a logical qubit.

A vacant intermediate trap can provide routing flexibility.
14.2 Defective traps
Support an optional architecture mask containing:
- Unavailable traps.
- Disabled transport edges.
- Temporarily reserved interaction sites.
A compiler must not route through unavailable resources.

Dynamic hardware failure during execution is outside the initial scope.

15. Zone representation
Support:
- Storage zone.
- Interaction zone.
- Readout zone.
- Transfer or buffer zone.
Each zone defines:
- Member traps.
- Capacity.
- Supported operation types.
- Gate eligibility.
- Movement restrictions.
- Illumination behavior where relevant.
Zone geometry may be represented using:
- Explicit member trap identifiers.
- Rectangular bounds for visualization.
- Polygons where required.
Do not infer operational legality solely from whether coordinates appear visually inside a rectangle.

Use explicit architecture constraints.
15.1 Storage zone
Normally intended to hold atoms not currently participating in certain gates.

Do not universally assume that storage zones cannot execute single-qubit gates.

Capabilities depend on the selected model.
15.2 Interaction zone
Contains sites suitable for entangling operations.

Represent legal interaction pairs explicitly or derive them using documented geometric rules.
15.3 Readout zone
Contains measurement-capable sites.

Terminal measurement must occur at a legal readout location unless the architecture explicitly permits other behavior.

16. Separate hardware transport abstractions
This separation is essential.

Implement distinct transport models rather than pretending that all neutral-atom architectures share identical movement capabilities.
Model A: Independent discrete movement
Initial development model.

Atoms move along predefined edges between trapping sites.

Properties:
- Discrete source and destination.
- Explicit edge duration.
- Occupancy constraints.
- Edge and vertex conflict checks.
- Configurable parallelism.
This model is an engineering abstraction.

It is not a faithful representation of general AOD motion.
Model B: Independent geometric movement
Atoms follow supported piecewise-linear trajectories through a two-dimensional region.

Validate:
- Minimum separation.
- Boundaries.
- Movement speed.
- Stationary-atom clearance.
- Resource limits.
This model still permits independent motion.

Clearly label it as an idealized geometric transport abstraction.
Model C: Fixed-lane movement
Atoms move only through architecture-defined lanes, paths or transport primitives.

Represent:
- Lane identifier.
- Source and destination addresses.
- Geometry.
- Travel duration.
- Lane capacity.
- Shared control resources.
- Compatible concurrent operations.
- Transfer requirements.
- Intermediate waypoints.
Investigate Bloqade Lanes for realistic fixed-lane representations.

Do not claim compatibility until genuine integration tests succeed.
Model D: Coupled AOD movement
Advanced extension.

Represent transport through explicitly controlled AOD rows and columns.

An atom associated with row r and column c has a position derived from their controlled coordinates.

For example:
atom_position(t) = (column_position[c](t), row_position[r](t))
Atoms sharing a row or column cannot generally move independently along the corresponding axis.

Implement:
- Beam identity.
- Row and column positions.
- Beam ordering.
- Minimum spacing.
- Shared-axis motion.
- Allowed transfers.
- AOD capacity.
- Resource compatibility.
Do not model arbitrary independent atom trajectories as physically valid AOD motion.

If only a restricted subset of AOD operations is implemented, label the profile accordingly.

17. AOD constraints
Research actual hardware abstractions before implementing this subsystem.

The following constraints are typical modeling concerns, not universal hardware specifications.
17.1 Beam ordering
For adjacent controlled rows:
y[r+1](t) - y[r](t) >= minimum_row_spacing
For adjacent columns:
x[c+1](t) - x[c](t) >= minimum_column_spacing
Check these conditions over the entire supported trajectory interval.
17.2 Shared movement
Atoms sharing a controlled row must follow its y-coordinate.

Atoms sharing a controlled column must follow its x-coordinate.

Reject schedules that request inconsistent simultaneous coordinates.
17.3 Transfer legality
When moving between static and mobile traps:
- Source must contain the atom.
- Destination trapping mechanism must be available.
- Positions must align within the configured tolerance.
- Required resources must be allocated.
- Transfer duration must be respected.
- Atom identity must be preserved.
Do not permit teleportation through unmodeled transfer instructions.
17.4 Cartesian intersections
Research how the chosen architecture handles occupied and unoccupied row-column intersections.

Do not assume every possible AOD intersection necessarily contains an atom.

Model occupied mobile sites and relevant physical constraints explicitly.
17.5 Movement and gate compatibility
Some architectures may prohibit certain gates during transport or transfer.

Others may support overlapping operations under specific control conditions.

Encode these policies in the architecture.

Do not assume all physical operations can run concurrently.

18. Gate model
Define a native gate capability schema.

Possible initial operations:
- RX.
- RY.
- RZ.
- CZ.
- Measurement.
- Optional global rotations.
Each gate capability should define:
- Name.
- Arity.
- Parameter semantics.
- Legal zones.
- Duration.
- Resource requirements.
- Whether local or global.
- Interaction distance requirements.
- Spectator rules.
18.1 Initial target gate set
For the synthetic initial architecture, choose a convenient universal digital gate set such as:
rx(theta)
rz(theta)
cz
Use documented Qiskit decomposition routines where appropriate.

This is a synthetic target basis, not a claim about every neutral-atom device.
18.2 Global versus local gates
This distinction is critical.

A global rotation affecting an entire zone is not equivalent to a local rotation on one selected atom.

When lowering to a hardware model with global RY and local RZ:
- Use correct decomposition or selective-control strategies.
- Model every atom affected.
- Preserve spectator semantics.
- Verify resulting logical behavior.
- Reject unsupported transformations.
Do not replace a local gate with global illumination while ignoring other atoms.
18.3 Entangling gates
For a CZ operation:
- Both atoms must exist.
- Both must be in eligible locations.
- Their geometry must satisfy the architecture's interaction conditions.
- The operation must respect resource capacity.
- Other active gates must be compatible.
- Spectator atoms must satisfy the configured exclusion or exposure policy.
Do not use a single universal Rydberg radius as a complete physical model.

Distinguish:
- Intended interaction eligibility.
- Minimum interatomic separation.
- Spectator exclusion distance.
- Residual crosstalk assumptions.

19. OpenQASM and circuit frontend
Support OpenQASM 2 initially.

Add supported OpenQASM 3 ingestion after the core works.

Use an established parser or Qiskit frontend.

Do not implement a complete OpenQASM parser using regular expressions.
19.1 Required frontend operations
- Load circuit.
- Validate qubit count.
- Validate classical bit count.
- Identify gate operations.
- Resolve supported gate parameters.
- Expand supported custom gate definitions.
- Normalize gate names.
- Preserve gate order.
- Preserve measurement mapping.
- Detect unsupported constructs.
- Produce normalized circuit IR.
19.2 Unsupported OpenQASM features
Initially reject:
- Arbitrary runtime loops.
- Dynamic conditionals.
- Mid-circuit classical feedback.
- Unresolved symbolic parameters.
- Calibration blocks.
- Pulse-level directives.
- Unsupported reset semantics.
- Untrusted external includes.
Clearly report the location and reason for rejection.

Do not silently remove unsupported circuit instructions.
19.3 Gate lowering
Use a tested lowering pipeline.

Example:
CX(control, target)
  =
H(target)
CZ(control, target)
H(target)
Then decompose H into the selected native basis using verified identities or established compiler utilities.

Validate global phase handling.

Do not manually invent arbitrary gate decomposition formulas without checking their unitary semantics.
19.4 No hidden routing
When using Qiskit for basis translation:
- Ensure the frontend does not introduce unwanted superconducting-style routing.
- Avoid automatically inserting coupling-map SWAPs unless this is an explicit baseline.
- Record optimization settings.
- Use the same normalized circuit across comparable compiler experiments.

20. Logical intermediate representation
Create a simple typed logical IR.

Each gate should contain:
- Stable operation identifier.
- Gate type.
- Logical qubit identifiers.
- Gate parameters.
- Original circuit instruction index.
- Dependency identifiers.
- Classical targets if applicable.
- Optional transformation provenance.
Example:
LogicalGate(
    id="g17",
    kind="cz",
    qubits=("q2", "q5"),
    parameters=(),
    predecessors=("g12", "g15")
)
Gate identifiers must be unique and deterministic where feasible.
20.1 Circuit identity
Hash the canonical normalized circuit.

Store:
- Original source hash.
- Normalized IR hash.
- Frontend version.
- Lowering configuration.
- Global phase where represented.
A schedule must identify the circuit it implements.
20.2 Dependency graph
Construct a directed acyclic graph.

Initially add dependencies between consecutive operations acting on each logical qubit.

Preserve:
- Required gate order.
- Barrier semantics.
- Measurement dependencies.
- Classical dependencies when supported.
Do not reorder gates on a shared logical qubit unless a validated commutation transformation permits it.
20.3 Commutation
Potential future optimization:
- Commuting CZ operations.
- Compatible diagonal gates.
- Operations on disjoint qubits.
Only relax dependencies after establishing correctness.

Record which transformation justified each relaxation.

21. Physical schedule intermediate representation
Build a separate physical IR.

This is the central interchange format.

The physical IR must not be merely a list of qubit positions after each logical layer.

Represent explicit timed operations.

Possible operation types:
LOAD
TRANSFER
MOVE
MOVE_BATCH
WAIT
LOCAL_GATE
GLOBAL_GATE
ENTANGLE
MEASURE
BARRIER
Each operation should contain:
- Unique operation identifier.
- Operation kind.
- Start time.
- Duration.
- Atom identifiers.
- Logical gate references where applicable.
- Required resources.
- Source and destination where applicable.
- Trajectory.
- Operation parameters.
- Dependency references.
21.1 Example instruction
{
  "id": "move_004",
  "kind": "MOVE",
  "start_ns": 12000,
  "duration_ns": 4000,
  "atoms": ["a0"],
  "source": "storage_0",
  "destination": "interaction_0",
  "path": ["storage_0", "buffer_0", "interaction_0"]
}
Actual schema requirements must be determined by the selected transport model.
21.2 Batch operations
A batch must include:
- Individual atom identities.
- Shared resource use.
- Trajectories or supported motion primitives.
- Start and end times.
- Batch-specific constraints.
Do not count a batch as one transported atom.

Report batch count and per-atom movements separately.
21.3 Schedule metadata
Include:
- Schema version.
- Schedule identifier.
- Circuit hash.
- Architecture hash.
- Initial atom mapping.
- Compiler method.
- Configuration.
- Random seed.
- Cost model version.
- Creation metadata.
Do not include a trusted valid flag that the validator simply accepts.

22. Schedule execution semantics
Define precise timing semantics before implementing scheduling.

Use nonnegative integer start times and positive durations for physical operations.

Represent resource occupancy using half-open intervals:
[start, end)
An operation ending at time t releases its resource before a compatible operation beginning at time t.

Document ordering for simultaneous events.

For example:
1. Finish transfers and movements.
2. Update trap occupancy.
3. Release resources.
4. Validate new operations.
5. Allocate resources.
6. Begin operations.
Atomic batch transitions may require simultaneous handling.

Do not process atoms in arbitrary dictionary order if this changes physical validity.
22.1 Atom state machine
Possible states:
- HELD_STATIC.
- HELD_MOBILE.
- IN_TRANSFER.
- IN_MOTION.
- MEASURED.
- INACTIVE.
Define legal transitions.

Initially avoid implicit loading or unloading.
22.2 Terminal measurement
Specify whether measurement:
- Leaves atom physically present.
- Marks its logical state as consumed.
- Changes its availability.
The behavior must come from the architecture abstraction.

23. Initial placement engine
Initial placement can substantially affect later movement cost.

Implement several strategies.
23.1 Sequential baseline
Assign logical qubits to available storage traps in deterministic order.

This is the simplest baseline.
23.2 Seeded random placement
Assign atoms randomly using a recorded seed.

Use multiple seeds for experimental comparisons.

Do not report only the best random result.
23.3 Interaction graph
Construct a weighted graph:
vertices = logical qubits

edge_weight(i, j) = number of required two-qubit interactions
Extend it with:
- Interaction frequency.
- Temporal proximity.
- Front-layer interactions.
- Locality patterns.
23.4 Interaction-aware placement
Attempt to place frequently interacting qubits in locations that reduce future transport cost.

Possible approaches:
- Greedy weighted-degree ordering.
- Graph partitioning.
- Local swap search.
- Matching-based assignment.
- Spectral layout as an optional experiment.
Measure actual benefits.

Do not assume a placement heuristic improves every circuit family.
23.5 Assignment optimization
When assigning atoms to interaction slots, construct a cost matrix.

Example:
C[q, s] = estimated movement cost from atom q to site s
Use a Hungarian assignment method where independent linear assignment is adequate.

Document that coupled pair placement or shared movement constraints may not be representable by a simple linear assignment.

Validate the complete assignment afterward.

24. Gate scheduling
Develop a dependency-aware gate scheduler.
24.1 Ready queue
At any point, a gate is ready if all required predecessors have completed.

Maintain:
- Unscheduled operations.
- Scheduled operations.
- Completed operations.
- Current dependency counts.
- Ready operations.
Use stable tie-breaking for deterministic runs.
24.2 Logical disjointness
Two gates acting on disjoint logical qubits may be candidates for parallel execution.

This is necessary but not sufficient for physical compatibility.
24.3 Conflict graph
For candidate gates, build a conflict graph.

Vertices represent gate operations.

Add edges when operations conflict because of:
- Shared logical qubits.
- Shared atom identities.
- Shared interaction sites.
- Shared control resources.
- Spatial exclusion.
- Spectator exposure.
- Hardware resource capacities.
A valid parallel gate set corresponds to a compatible subset of operations.

Implement:
- Greedy independent-set selection.
- Weighted matching where applicable.
- Small exact subset selection for comparison.
24.4 Edge coloring
For appropriate commuting two-qubit gate workloads, investigate edge coloring of interaction graphs.

Each color class can represent logically disjoint entangling pairs.

However:
- Circuit dependencies may prevent arbitrary reordering.
- Physical constraints may require additional splitting.
- Global illumination can introduce further conflicts.
Never treat graph coloring alone as a complete physical scheduler.
24.5 Gate priority
Experiment with priorities based on:
- Critical path length.
- Number of successors.
- Current atom locations.
- Movement cost.
- Reuse potential.
- Interaction-zone availability.
Record which priority strategy is used.

25. Routing graph
For discrete and fixed-lane models, construct a transport graph.

Vertices represent valid transport locations.

Edges represent supported movement primitives.

Each edge should contain:
- Source.
- Destination.
- Distance.
- Duration.
- Resource identifiers.
- Directionality.
- Clearance information.
- Transfer requirements.
- Capacity.
Edges may be directed.

Do not assume every connection is reversible.
25.1 Shortest path
Use Dijkstra or A* search.

Possible cost functions:
- Movement distance.
- Movement duration.
- Number of transfers.
- Estimated transport error.
- Weighted combinations.
For exact integer metrics, avoid unnecessary floating-point arithmetic.
25.2 Unreachable destinations
Return a structured failure if no legal route exists.

Do not move an atom through an unmodeled edge to avoid a routing failure.

26. Multi-atom routing
Implement in stages.
26.1 Sequential router
Move one atom at a time.

Respect:
- Occupancy.
- Destination availability.
- Movement geometry.
- Transport resources.
This is the first physically checked baseline.

If a required destination is occupied, route through legal empty intermediate traps where possible.
26.2 Reservation table
Represent reservations across space and time.

Reserve:
- Trap occupancy.
- Movement edges.
- Lane resources.
- Shared transport controls.
- Interaction resources.
Support time intervals rather than only integer snapshots if operations have variable duration.
26.3 Prioritized routing
Choose an order for transporting atoms.

For each atom:
1. Construct its goal.
2. Find a legal route considering existing reservations.
3. Reserve the route.
4. Continue with the next atom.
If routing fails:
- Try an alternative priority order.
- Reassign target slots.
- Add waits.
- Use an available intermediate location.
- Fall back to a safe sequential strategy.
Prioritized routing is incomplete in general.

Failure does not prove that no feasible schedule exists.
26.4 Conflict-based search
Optional extension for small instances.

Investigate conflict-based search or similar multi-agent pathfinding methods.

Adapt only when the chosen transport model matches the algorithm's assumptions.

Traditional grid MAPF vertex and edge conflicts do not capture every AOD or continuous geometric constraint.

27. Continuous trajectory collision checking
This must be implemented carefully.

Checking atom positions only at movement endpoints is insufficient.

Two trajectories can intersect between endpoints.
27.1 Piecewise-linear trajectory model
For one constant-velocity movement interval:
p_i(t) = p_i0 + v_i * t
For two atoms:
r(t) = p_i(t) - p_j(t)
Define:
r0 = p_i0 - p_j0
v = v_i - v_j
Squared separation:
d²(t) = dot(r0 + v*t, r0 + v*t)
The minimum occurs at an endpoint or the stationary point:
t* = -dot(r0, v) / dot(v, v)
Clamp t* to the overlapping time interval.

If relative velocity is zero, separation is constant.

Evaluate the minimum squared distance and compare against the architecture's squared minimum separation.
27.2 Piecewise segments
For piecewise-linear paths:
- Divide trajectories into segments.
- Determine overlapping time intervals.
- Evaluate minimum separation over each overlap.
- Report the earliest or most severe violation.
27.3 Stationary atoms
Stationary atoms are trajectories with zero velocity.

Moving atoms must maintain clearance from them unless the architecture explicitly permits a special transfer operation.
27.4 Example collision fixture
Atom A moves from (0, 0) to (10, 10).

Atom B moves from (10, 0) to (0, 10).

Both movements occur during the same interval.

Their endpoints are distinct.

Their trajectories cross at the midpoint.

The validator must reject this schedule under a positive minimum-separation requirement.
27.5 Numerical robustness
Test:
- Exact intersection.
- Near misses.
- Touching safety boundaries.
- Zero relative velocity.
- Zero-length path segments.
- Different movement start times.
- Partially overlapping intervals.
- Stationary obstacles.
- Integer rounding edge cases.
Do not claim continuous collision safety using only frame sampling.
27.6 Nonlinear trajectories
Initially reject unsupported nonlinear movement profiles.

For future acceleration-aware trajectories, use a mathematically justified conservative bound or appropriate continuous minimization method.

Do not reuse the linear-motion formula for arbitrary curves.

28. Independent schedule validator
This is a primary project contribution.

The validator must be independent of the compiler's decision-making logic.

It receives:
- Approved architecture.
- Normalized logical circuit.
- Initial mapping.
- Physical schedule.
- Selected validation profile.
It reconstructs execution rather than trusting compiler-reported metrics.
28.1 Trust boundaries
The compiler may propose:
- Initial placements.
- Gate groups.
- Routes.
- Physical schedules.
- Optimization candidates.
The validator determines whether they satisfy the declared constraints.

The optimizer must not modify the architecture to make a candidate valid.

Do not permit a schedule to override safety distances, native gate rules or resource capacities.
28.2 Validation layers
Layer 1: Schema validation.

Layer 2: Identity and mapping validation.

Layer 3: Temporal consistency.

Layer 4: Trap occupancy.

Layer 5: Transport legality.

Layer 6: Continuous geometry.

Layer 7: AOD or lane constraints.

Layer 8: Resource capacities.

Layer 9: Gate eligibility.

Layer 10: Spectator and interaction restrictions.

Layer 11: Logical gate coverage.

Layer 12: Logical dependency preservation.

Layer 13: Terminal measurement mapping.

Layer 14: Optional logical equivalence verification.
28.3 Validation statuses
Support:
- VALID.
- INVALID.
- UNSUPPORTED.
- INCONCLUSIVE.
- TOOL_ERROR.
- NOT_RUN.
Distinguish:
- Valid under a synthetic model.
- Valid under a restricted lane model.
- Valid under a verified AOD subset.
- Accepted by an external SDK validator.
A VALID result under one architecture must not imply validity under another.
28.4 Diagnostic structure
Each violation should contain:
- Stable violation code.
- Severity.
- Operation identifiers.
- Atom identifiers.
- Time interval.
- Resource identifiers.
- Violated constraint.
- Expected condition.
- Observed values.
- Relevant geometry.
- Suggested repair category.
Example:
code: MIN_SEPARATION_VIOLATION
atoms: [a0, a3]
operations: [move_4, move_7]
time_ns: 18400
required_distance_nm: 3000
observed_distance_nm: 1200
The example is illustrative and must not be presented as actual hardware data.
28.5 Error categories
Include:
- UNKNOWN_ATOM.
- UNKNOWN_TRAP.
- DUPLICATE_OCCUPANCY.
- INVALID_SOURCE_OCCUPANCY.
- OCCUPIED_DESTINATION.
- INVALID_TRANSPORT_EDGE.
- ILLEGAL_ZONE_TRANSITION.
- MIN_SEPARATION_VIOLATION.
- LANE_CAPACITY_EXCEEDED.
- AOD_ROW_ORDER_VIOLATION.
- AOD_COLUMN_ORDER_VIOLATION.
- AOD_SHARED_AXIS_VIOLATION.
- TRANSFER_ALIGNMENT_VIOLATION.
- TRANSPORT_SPEED_VIOLATION.
- RESOURCE_OVERLAP.
- GATE_OUTSIDE_SUPPORTED_ZONE.
- INTERACTION_RANGE_VIOLATION.
- SPECTATOR_EXPOSURE_VIOLATION.
- MISSING_LOGICAL_GATE.
- DUPLICATE_LOGICAL_GATE.
- INCORRECT_GATE_PARAMETER.
- DEPENDENCY_VIOLATION.
- MEASUREMENT_MAPPING_VIOLATION.
- ARCHITECTURE_HASH_MISMATCH.
Add further diagnostics as required.
28.6 Independence tests
Construct invalid schedules directly, without using the compiler.

Ensure the validator rejects them.

This prevents a compiler and validator from sharing the same incorrect assumption without detection.

29. Physical execution emulator
Implement an event-driven emulator of the supported architecture abstraction.

It should track:
- Time.
- Atom identity.
- Logical mapping.
- Physical location.
- Trap occupancy.
- Zone occupancy.
- Active movement.
- Active gates.
- Resource reservations.
- Completed logical operations.
- Measurement state.
29.1 Replay
Provide deterministic replay of a physical schedule.

At each event:
- Update completed operations.
- Validate preconditions.
- Apply the transition.
- Record resulting state.
- Generate relevant diagnostics.
29.2 Physical emulator versus quantum simulator
Distinguish these concepts.

The physical emulator tracks modeled positions and resources.

The quantum simulator tracks quantum states or logical circuit behavior.

Neither alone establishes complete real-world hardware accuracy.

Do not describe a classical animation of moving atoms as quantum state simulation.
29.3 Scalability
The physical emulator should handle larger circuits without exponential quantum-state allocation.

Quantum-state simulation should be optional and size-limited.

30. Logical semantics verification
A geometrically legal schedule can still implement the wrong quantum computation.

Therefore, validate logical behavior separately.
30.1 Operation reconstruction
Extract the effective logical gate sequence from the physical schedule.

Account for:
- Atom identities.
- Current logical mapping.
- Gate parameters.
- Native decomposition.
- Global operation effects.
- Measurement mapping.
Movement instructions should contribute identity operations to the ideal logical model unless the architecture explicitly models additional quantum effects.
30.2 Structural semantic verification
For schedules that preserve the normalized logical gate list:
- Verify every required gate appears exactly once.
- Check gate type.
- Check qubit operands.
- Check parameters.
- Check all required dependencies.
This can establish preservation of the specified gate sequence modulo permitted reorderings.
30.3 Small-circuit equivalence
Use Qiskit Operator or an appropriate equivalence tool on small circuits.

Compare the input and reconstructed circuit up to global phase.

Only compare unitary circuits using unitary equivalence.

Strip terminal measurements only for the appropriate unitary-prefix comparison, and separately validate the complete classical measurement mapping.

For measured or dynamic circuits, use suitable semantics rather than pretending all programs represent unitary operators.
30.4 Statevector testing
For additional smoke tests, compare outputs for selected input states.

However:

Passing a test starting only from the all-zero state does not prove general circuit equivalence.

Two different circuits may act identically on that particular state.

Do not present random-state testing as an exhaustive equivalence proof.
30.5 Scalable equivalence
Investigate MQT QCEC when circuit transformations justify it.

Distinguish:
- Structurally preserved.
- Numerically equivalent within tolerance.
- Proven equivalent by supported verification backend.
- Sampled agreement.
- Not verified.
- Inconclusive.
Never use the word PROVEN for a numerical comparison alone.

31. Initial baseline compiler
Build the simplest reliable compiler before implementing advanced optimization.

The baseline algorithm should:
1. Assign atoms to storage traps.
2. Process the circuit in dependency order.
3. Execute supported local gates at legal sites.
4. For each CZ, assign two interaction locations.
5. Transport the required atoms sequentially.
6. Execute the CZ.
7. Return atoms to storage.
8. Continue with remaining gates.
9. Move measured atoms to legal readout sites when necessary.
10. Independently validate the schedule.
This baseline may be inefficient.

Its purpose is to provide a transparent, correct comparison point.
31.1 Important baseline restriction
The baseline must obey the same architecture rules as advanced methods.

Do not construct an artificially weak or invalid baseline merely to demonstrate an improvement.

Where possible, include stronger established external baselines.

32. Heuristic compiler
After the baseline is reliable, implement a scalable heuristic compiler.
32.1 Main algorithm
Conceptually:
load circuit and architecture

construct dependency DAG

initialize atom placement

while unscheduled operations remain:

    identify ready gates

    construct candidate gate groups

    evaluate placement and transport costs

    choose a physically compatible group

    assign interaction sites

    generate legal transport plans

    reserve required resources

    schedule movements and gates

    update atom state

    preserve reusable placements when appropriate

generate terminal readout schedule

validate complete schedule

return schedule and evidence
The actual implementation must handle:
- No ready gates.
- Invalid dependency graph.
- Unreachable destinations.
- Occupied intermediate traps.
- Resource exhaustion.
- Routing deadlocks.
- Incomplete schedules.
- Timeouts.
- Architecture restrictions.
32.2 Cost-aware gate grouping
Evaluate candidate gate groups according to:
- Number of executable gates.
- Estimated transport duration.
- Estimated movement distance.
- Critical path impact.
- Reuse opportunities.
- Interaction-zone congestion.
Do not greedily maximize gate count while ignoring movement cost.
32.3 Lookahead
Investigate a small lookahead window.

Use upcoming gate interactions to decide whether atoms should:
- Remain in interaction zones.
- Return to storage.
- Move to another interaction pair.
- Occupy a legal buffer site.
Start with configurable lookahead values such as zero, one, two and four logical scheduling groups.

Treat these as experimental settings.

33. Qubit reuse optimization
Study ZAC and related work before implementing reuse.

The goal is to avoid unnecessary return-to-storage and re-entry movement.
33.1 Reuse example
Suppose the circuit contains consecutive entangling interactions involving the same logical qubit.

A simple baseline returns all participating atoms to storage after every gate.

A reuse-aware compiler may retain one or more atoms at a legal interaction location if the next operation can use them.
33.2 Reuse conditions
An atom may remain in an interaction zone only when:
- Future operations remain semantically valid.
- The occupied trap does not block higher-priority operations.
- The architecture allows continued residence.
- Spectator exposure remains legal.
- Required resources remain available.
- Retention improves the selected objective.
33.3 Reuse metrics
Report:
- Avoided storage round trips.
- Atoms retained between gate groups.
- Additional waiting time.
- Additional spectator exposure.
- Movement reduction.
- Makespan change.
- Modeled cost change.
Reuse may reduce distance while increasing exposure or congestion.

Do not assume it always improves estimated fidelity.

34. Exact optimization for small circuits
Implement an exact reference solver for small, explicitly defined instances.

Use OR-Tools CP-SAT initially.

Optional Z3 support can be investigated later.

The purpose is to establish reference optima or valid lower bounds for supported problem formulations.
34.1 Start with a restricted exact model
Initial scope:
- Fixed discrete transport graph.
- Known initial placement.
- Discrete time.
- Explicit edge durations.
- Small qubit count.
- Static logical gate dependencies.
- No unsupported global operations.
- Small interaction-zone capacity.
- Explicit movement conflict rules.
Do not initially attempt a full continuous nonlinear AOD optimization model.
34.2 Time-expanded representation
Construct a finite scheduling horizon H.

Represent each atom's possible location or transport state at each time step.

Possible binary variable:
x[q, s, t] = 1
when atom q occupies location s at time t.

Movement variables:
m[q, e, t] = 1
when atom q starts traversing edge e at time t.

Gate execution variables:
z[g, k, t] = 1
when gate g executes using compatible physical placement option k starting at time t.

For edges with duration greater than one tick, explicitly model in-transit state or use compatible interval/flow constraints.

Do not allow an atom to remain at its source and simultaneously appear at its destination during transport.
34.3 Position constraints
For each live atom and time step:
- Exactly one valid occupancy or transport state.
For each trap and time step:
- At most one occupying atom.
34.4 Movement continuity
A change in atom location must correspond to a valid movement or transfer primitive.

Enforce consistency between:
- Source occupancy.
- Movement initiation.
- Intermediate transport state.
- Arrival.
- Destination occupancy.
34.5 Gate constraints
Every logical gate must execute exactly once.

Gate execution requires:
- Correct atom identities.
- Legal locations.
- Required duration.
- No conflicting movement.
- Available resources.
- Completed logical predecessors.
34.6 Dependency constraints
For each required dependency:
start(successor) >= end(predecessor)
Use gate durations rather than merely comparing layer numbers.
34.7 Resource constraints
Examples:
- Maximum simultaneous moves.
- Exclusive lane reservations.
- Interaction resource capacity.
- Per-atom operation exclusivity.
- Transfer resource capacity.
Where geometric conflicts can be precomputed, create forbidden simultaneous primitive combinations.

Ensure the encoded conflict relation agrees with the independent validator.
34.8 Objective
Initial objective:
minimize makespan
Alternative objective:
minimize total movement distance
Later investigate:
- Lexicographic minimization.
- Weighted multi-objective optimization.
- Minimum transport count.
- Minimum modeled log-error cost.
For lexicographic optimization:
1. Solve the primary objective.
2. Fix the proven primary optimum if established.
3. Optimize the secondary objective.
Do not claim lexicographic optimality if the first solve only found a feasible solution.
34.9 Solver statuses
Record:
- OPTIMAL.
- FEASIBLE.
- INFEASIBLE.
- UNKNOWN.
- MODEL_INVALID.
- Execution error.
An INFEASIBLE result applies only to the encoded problem, horizon and abstraction.

A feasible solution found before timeout is not necessarily optimal.
34.10 Optimality evidence
Store:
- Objective value.
- Best available objective bound.
- Solver status.
- Scheduling horizon.
- Time limit.
- Solver version.
- Number of search workers.
- Random seed.
- Problem size.
- Constraint count.
- Wall-clock time.
For a positive minimization objective and a valid lower bound, calculate an appropriately defined optimality gap.

Example:
gap = (upper_bound - lower_bound) / upper_bound
Handle zero-valued objectives separately.

Explain the denominator convention in every report.
34.11 Scope of optimality
A schedule proven optimal for:
- Fixed initial placement.
- Fixed hardware abstraction.
- Fixed native gate sequence.
- Discrete time.
- Specified scheduling horizon.
is not automatically globally optimal for all neutral-atom hardware or all circuit transformations.

State exactly what was optimized.

35. Exhaustive search reference implementation
For tiny instances, independently implement a brute-force or breadth-first reference search.

This is essential for testing the CP-SAT formulation.

Use very small cases:
- Two or three atoms.
- A few traps.
- Short gate sequences.
- Small finite horizons.
Enumerate legal transitions and calculate the true optimum for the restricted state space.

Compare:
- Exhaustive solution.
- CP-SAT result.
- Independent validator.
- Heuristic result.
If CP-SAT reports a better result than exhaustive search under identical assumptions, investigate the formulation before trusting either.

Do not rely exclusively on the exact solver to validate its own model.

36. Lower bounds
Implement simple analytically justified lower bounds.
36.1 Critical path bound
The sum of gate durations along the longest required dependency path provides a lower bound on makespan, assuming nonnegative movement time.
36.2 Resource workload bound
For an operation class with total required duration W and at most C simultaneously available equivalent resources:
makespan >= W / C
Use correct integer rounding when needed.

Ensure this bound is valid for the particular resource model.
36.3 Entangling-stage bound
For applicable two-qubit gate structures:
- Maximum interactions incident on a qubit.
- Required dependency depth.
- Available interaction-pair capacity.
may produce useful lower bounds on entangling stages.

Document assumptions.

Do not mistake heuristic estimates for mathematically valid lower bounds.
36.4 Benchmark-derived bounds
Investigate NAKO's constructive benchmark optima.

Reuse verified reference schedules where compatible.

Compare only under the same operational model.

37. Schedule repair engine
An important standalone feature is repairing invalid imported or generated schedules.

The repair engine receives structured diagnostics from the independent validator.
37.1 Initial repair strategies
Implement:
- Delay conflicting operation.
- Insert legal wait.
- Split incompatible movement batch.
- Split incompatible entangling group.
- Reroute an atom.
- Reassign a destination trap.
- Restore missing transfer.
- Recompute affected operation start times.
Do not introduce new logical gates merely to conceal a movement violation.
37.2 Local repair window
For an invalid operation at time t:
1. Identify affected atoms and resources.
2. Identify dependent operations.
3. Select a bounded repair interval.
4. Preserve the state entering that interval.
5. Modify only the affected schedule region.
6. Reconstruct downstream timing and occupancy.
7. Validate the entire resulting schedule.
37.3 Example repair
Two simultaneous movements share an exclusive lane.

Possible repair:
- Delay the second movement until the lane is released.
- Update all dependent operations.
- Recalculate makespan.
- Validate the complete schedule.
A simple time shift may create a new downstream collision.

Never assume a localized fix preserves the validity of later operations.
37.4 Repair policies
Provide:
- First valid repair.
- Minimum added makespan among generated proposals.
- Minimum added movement.
- Bounded local exact repair as an optional extension.
37.5 Repair budgets
Configure:
- Maximum attempts.
- Maximum local search horizon.
- Maximum candidate schedules.
- Maximum solver time.
- Maximum cumulative runtime.
Stop with an explicit status if no valid repair is found.

A repair failure does not prove that the schedule is unrepairable.

38. Execution time model
Create a configurable timing model.

Operation durations may include:
- Local gate duration.
- Entangling gate duration.
- Transfer duration.
- Movement duration.
- Settling duration.
- Measurement duration.
- Control overhead.
38.1 Movement timing
Start with a documented simple model:
travel_time = distance / configured_speed
Add configured fixed overheads.

Use explicit conservative rounding to integer time units.

This is a kinematic approximation.
38.2 Optional acceleration-limited movement
For a simplified symmetric acceleration/deceleration profile with acceleration a and speed limit v:

If the movement distance d is small enough that maximum speed is not reached:
time = 2 * sqrt(d / a)
Otherwise:
time = d / v + v / a
This is an idealized trapezoidal/triangular velocity model.

Validate units and assumptions before use.

Do not claim it models realistic atomic heating, adiabatic transport or hardware control trajectories.
38.3 Makespan
Define:
makespan = latest required operation end - earliest schedule start
Record all relevant operation classes.

Do not estimate physical duration using only the number of logical gate layers.
38.4 Parallelism
For simultaneous operations, measure actual interval overlap.

Do not simply sum their durations when calculating makespan.

Report cumulative resource activity separately.

39. Movement metrics
Calculate:
- Total atom path length.
- Number of per-atom move segments.
- Number of movement instructions.
- Number of movement batches.
- Number of transfers.
- Maximum movement distance for one atom.
- Mean movement distance per atom.
- Movement duration per atom.
- Zone transitions.
- Intermediate trap usage.
- Idle time.
- Number of interaction stages.
- Gate concurrency.
- Lane utilization.
- Interaction-zone utilization.
Clearly define how each metric is counted.

A movement batch transporting ten atoms may represent:
- One batch.
- Ten atom movements.
- Multiple path segments.
- Different aggregate distances.
Do not conflate these quantities.

40. Modeled fidelity and survival
This subsystem requires scientific caution.

A scalar cost model is not a complete quantum noise simulation.

Distinguish:
- Gate success proxy.
- Atom survival probability.
- Decoherence proxy.
- Estimated physical execution quality.
- Actual quantum-state fidelity.
- Experimental hardware measurement.
40.1 Illustrative factorized model
A configurable proxy may combine:
score =
    gate_factor
    * transfer_factor
    * survival_factor
    * coherence_factor
    * spectator_factor
Each term must have documented meaning.
40.2 Gate component
For an independent per-operation success proxy:
gate_factor =
    product over operations of (1 - assumed_error_probability)
Do not automatically interpret this product as true quantum-state fidelity.

Correlated and coherent errors can invalidate such an interpretation.
40.3 Transfer survival
For modeled transfer survival probability s:
transfer_survival = s ^ number_of_transfers
If probability depends on transfer type, use individual values.
40.4 Distance-dependent movement model
An optional illustrative model:
survival(d) = exp(-alpha * d)
where alpha has inverse-distance units.

This is a synthetic modeling choice unless supported by cited calibration data.

Do not present arbitrary alpha values as experimental measurements.
40.5 Decoherence model
An optional coherence proxy:
coherence_factor =
    exp(-sum of configured exposure times / coherence times)
Document whether the modeled exposure represents:
- Total atom lifetime.
- Idle time.
- Transport time.
- Zone-specific residence.
A T2-derived coherence decay factor is not automatically equivalent to average gate fidelity.
40.6 Numerical stability
For long circuits, products of many probabilities can underflow.

Compute additive logarithmic costs:
negative_log_score = -sum(log(individual_factors))
Handle probabilities of zero explicitly.

Report log-cost values alongside the scalar proxy where useful.
40.7 Avoid double counting
Do not count the same physical error twice.

For example:
- A transfer error may already include loss.
- A zone exposure model may already include some decoherence.
- A quoted gate infidelity may include multiple effects.
Document all included and excluded error sources.
40.8 Parameter provenance
Every physical parameter must be labeled:
- Synthetic.
- Literature-derived.
- User-provided.
- Public experimental estimate.
- Hardware-calibrated, only when genuinely available.
Record the source, units and applicability.

Do not attribute literature parameters to a commercial machine without evidence.

41. Sensitivity and robustness analysis
Compiler conclusions may depend strongly on assumed hardware parameters.

Implement configurable parameter sweeps.

Investigate:
- Movement speed.
- Transfer duration.
- Gate duration.
- Interaction-zone capacity.
- Minimum spacing.
- Transfer survival.
- Coherence time.
- Spectator exposure cost.
For each sweep:
- Keep circuit workload fixed.
- Record architecture changes.
- Recompile when required.
- Validate schedules against the relevant architecture.
- Compare results using the appropriate model.
Distinguish:
- Reevaluating an existing schedule under different cost assumptions.
- Recompiling for different physical constraints.
These are different experiments.
41.1 Robust schedule comparison
Investigate whether one schedule remains competitive across a range of plausible cost parameters.

Report sensitivity rather than choosing one favorable assumption.

If no reliable hardware calibration is available, use explicitly synthetic ranges.

42. Optional quantum noise simulation
After the core compiler and physical cost model are established, investigate small-circuit simulation using Qiskit Aer or another supported simulator.

Possible modeled effects:
- Depolarizing noise.
- Phase damping.
- Amplitude damping.
- Simplified transport-associated errors.
Do not treat atom loss as ordinary depolarizing noise without explaining the modeling difference.

A true loss or erasure process may require explicit additional semantics.
42.1 Limits
Statevector and density-matrix simulation scale exponentially.

Use small circuits.

Compare:
- Ideal logical circuit.
- Reconstructed compiled circuit.
- Optional noisy execution under the same model.
Do not claim experimental hardware validation based on synthetic noise simulation.

43. Optimization architecture
Optimization should operate only on valid schedules or explicitly labeled repair candidates.
43.1 Candidate transformations
Investigate:
- Alternative initial placement.
- Gate regrouping.
- Movement batching.
- Qubit reuse.
- Lane reassignment.
- Alternative intermediate traps.
- Local time shifts.
- Reduced idle time.
- Interaction-site reassignment.
- Lookahead changes.
Each candidate must be independently validated.
43.2 Objective hierarchy
Correctness is a hard constraint.

Do not trade logical or physical validity for better metrics.

Among valid schedules, optimize configured objectives.

Examples:
- Minimize makespan.
- Minimize movement distance.
- Minimize transfer count.
- Minimize modeled negative log-score.
- Minimize compilation time.
Compilation time and execution time are distinct.
43.3 Pareto optimization
Implement Pareto-front analysis.

A candidate dominates another when it is no worse in every selected comparable objective and strictly better in at least one.

Exclude:
- Invalid schedules.
- Incomplete schedules.
- Candidates with missing required metrics.
- Incompatible architecture configurations.
43.4 Local search
Implement a small bounded local-search controller.

Start from a valid heuristic schedule.

Generate alternative decisions.

Evaluate them under fixed constraints.

Accept improvements according to a documented policy.

Record rejected candidates and reasons.

Do not continue indefinitely.

44. Cross-architecture evaluation
One proposed engineering differentiator is schedule portability analysis.

Given the same normalized logical circuit:
- Compile under an idealized movement model.
- Compile under a fixed-lane model.
- Compile under a supported coupled-AOD model.
Compare:
- Feasibility.
- Movement cost.
- Makespan.
- Required transfer count.
- Parallelism.
- Compilation time.
44.1 Important fairness rules
Different architectures may use different physical primitives.

An arbitrary-motion instruction may require multiple lane movements.

Do not compare raw instruction counts without defining a common metric.

Do not call a fixed-lane schedule worse solely because it contains more serialized instructions.

Compare equivalent physical quantities where possible.
44.2 Schedule compatibility check
Implement a tool that reports why a schedule from one architecture cannot execute on another.

Examples:
- Unavailable path.
- Unsupported movement primitive.
- Invalid trap location.
- Incompatible gate set.
- Shared control violation.
- Missing transfer.
Do not silently translate unsupported instructions without preserving semantics.
44.3 Portability status
Possible results:
- Directly compatible.
- Requires supported translation.
- Incompatible.
- Insufficient architecture information.

45. External compiler interoperability
Integrate existing compilers incrementally.

Do not recreate all their functionality.
45.1 Common adapter interface
Each adapter should declare:
- Supported input formats.
- Supported gate basis.
- Supported architectures.
- Tool version.
- Required installation.
- Output format.
- Available metrics.
- Exportable schedule details.
- Known limitations.
45.2 ZAC adapter
Investigate:
- Native circuit inputs.
- Architecture configuration.
- Output schedule format.
- ZAIR or available representations.
- Published examples.
Import the output only when its semantics can be reliably interpreted.

If exact trajectory information is unavailable, report partial validation.
45.3 MQT QMAP adapter
Study maintained zoned compiler APIs.

Support compatible:
- Architecture loading.
- Gate lowering.
- Routing-aware compilation.
- Schedule import.
- Statistics extraction.
Do not assume the superconducting exact mapper is an exact neutral-atom optimizer.

These are different capabilities.
45.4 Bloqade Lanes adapter
Investigate actual architecture and bytecode APIs.

Potential tasks:
- Convert supported AtomRoute architectures.
- Import fixed-lane movement instructions.
- Export compatible operations.
- Invoke upstream validation.
- Compare independent diagnostics.
If compatibility requires unsupported operations, reject or document the partial translation.
45.5 NAKO adapter
Where artifacts are available:
- Import benchmark instances.
- Import executable reference schedules.
- Preserve known objective targets.
- Reproduce compatible resource metrics.
Do not reinterpret an optimal result under a different architecture as the optimum for AtomRoute.
45.6 Adapter security
External tools should execute through explicit configured commands.

Apply:
- Timeouts.
- Validated paths.
- Restricted working directories.
- Captured stdout/stderr.
- Dependency version recording.
Do not automatically execute untrusted downloaded scripts.

46. Benchmark suite
Build multiple complementary benchmark categories.
46.1 Tiny correctness fixtures
Create manually inspectable circuits:
1. Single-qubit rotation.
2. Bell-state circuit.
3. Three-qubit GHZ circuit.
4. Two independent CZ gates.
5. Two CZ gates sharing a qubit.
6. Repeated CZ interactions.
7. Circuit requiring a transport buffer.
8. Circuit requiring terminal measurement.
These establish correctness, not scalability.
46.2 Structured circuit families
Implement deterministic generators for:
- GHZ.
- Linear graph states.
- Grid graph states.
- Star interaction graphs.
- QFT.
- Small quantum arithmetic.
- QAOA on line graphs.
- QAOA on grids.
- QAOA on random regular graphs.
- Repeated interaction chains.
- Sparse random circuits.
- Dense random interaction circuits.
Use supported gate lowering consistently.
46.3 Hardware stress fixtures
Create architectures with:
- One transport lane.
- Multiple independent lanes.
- Shared transport resources.
- Limited interaction capacity.
- Occupied buffer traps.
- Unavailable traps.
- One-way paths.
- Narrow clearances.
- AOD ordering constraints.
- Different spectator restrictions.
46.4 Invalid schedule suite
Create deliberate violations:
- Two atoms in one trap.
- Incorrect atom identity.
- Collision between trajectory endpoints.
- Shared resource overlap.
- Unsupported movement.
- Incorrect destination.
- Illegal entangling gate location.
- Missing logical gate.
- Duplicate logical gate.
- Wrong gate parameter.
- Incorrect dependency order.
- Invalid measurement mapping.
- AOD row crossing.
- AOD column crossing.
- Shared-axis inconsistency.
Every fixture must have an independently reviewed expected result.
46.5 External benchmarks
Investigate:
- QASMBench.
- MQT Bench.
- SupermarQ.
- ZAC evaluation circuits.
- NAKO controlled workloads.
Preserve upstream versions and licenses.

Do not redistribute data without appropriate permissions.

47. Benchmark size progression
Use gradual scaling.
Tier A: Exact and exhaustive
Approximately:
- 2–5 qubits.
- Few traps.
- Few gate operations.
- Small finite horizon.
Compare exhaustive search and exact solver.
Tier B: Exact versus heuristic
Approximately:
- 4–8 qubits.
- Short to moderate circuits.
- Multiple architecture sizes.
Report solver completion rates and gaps.
Tier C: Heuristic scaling
Approximately:
- 8, 16, 32, 64 and 100 qubits where feasible.
- Multiple circuit densities.
- Multiple graph structures.
These sizes are starting targets.

Adjust based on measured runtime and resource use.
Tier D: External comparison
Use selected public circuits compatible with at least one available external compiler.

Do not select only circuits favorable to AtomRoute.

48. Experimental methodology
Predefine experiments before collecting the final evaluation data.
Research question 1
How frequently do schedules valid under a relaxed movement abstraction violate more restrictive lane or AOD constraints?
Research question 2
What is the optimality gap of practical routing heuristics on instances for which exact reference solutions exist?
Research question 3
Does qubit reuse reduce transport distance or execution duration across different circuit structures?
Research question 4
Can diagnostic-driven local repair recover valid schedules with lower cost than recompilation from scratch?
Research question 5
Which constraints produce the largest increase in makespan?
Research question 6
How sensitive are compiler rankings to hardware timing and noise assumptions?
Research question 7
Can a common validation and metric layer improve the comparability of independently generated schedules?

These questions may already overlap with existing research.

Refine them after the literature review.

Do not force a positive conclusion.

49. Baseline methods
Implement controlled comparison methods.

B0: Sequential placement and sequential routing.

B1: Dependency-aware gate grouping.

B2: Interaction-aware placement.

B3: Parallel routing with explicit reservations.

B4: Reuse-aware scheduling.

B5: Lookahead and cost-aware gate grouping.

B6: Local optimization and schedule repair.

B7: Exact solver for supported small instances.

External baselines:
- ZAC.
- MQT QMAP.
- Bloqade Lanes.
- NAKO reference schedules.
- Other maintained relevant compilers.
These are proposed comparison categories.

Only report methods actually implemented and executed.

Use consistent validation rules across internal baselines.

50. Ablation studies
Disable individual components:
- Interaction-aware placement.
- Gate grouping.
- Transport parallelism.
- Reuse.
- Lookahead.
- Local repair.
- Congestion cost.
- Critical-path priority.
- Spectator-aware scheduling.
- Cost-aware site assignment.
Evaluate how the removal affects:
- Valid schedule rate.
- Compilation time.
- Makespan.
- Movement distance.
- Transfer count.
- Gate parallelism.
- Modeled execution cost.
Do not disable correctness constraints and describe the resulting invalid schedule as an improved compiler.

Relaxed models may be studied experimentally, but label them clearly.

51. Fair external comparison
Ensure:
- Same original circuit.
- Same normalized native gate sequence where supported.
- Same hardware abstraction when possible.
- Same timing parameters.
- Same cost-model parameters.
- Same objective definitions.
- Comparable compilation budgets.
- Same computer for runtime measurement where feasible.
When identical hardware semantics cannot be established:
- Report the comparison as architecture-specific.
- Explain differences.
- Avoid direct claims of superiority.
Never combine published benchmark numbers from different hardware configurations into a misleading performance table.

52. Evaluation metrics
Compilation metrics
- End-to-end compilation time.
- Frontend time.
- Placement time.
- Scheduling time.
- Routing time.
- Optimization time.
- Independent validation time.
- Peak memory where measurable.
- Solver time.
- Timeout rate.
Validity metrics
- Valid schedule rate.
- Invalid schedule rate.
- Unsupported rate.
- Incomplete compilation rate.
- Violation categories.
- Logical operation coverage.
- Semantic equivalence outcomes.
Execution metrics
- Makespan.
- Total movement distance.
- Per-atom movement count.
- Movement batch count.
- Transfer count.
- Entangling-stage count.
- Mean gate concurrency.
- Peak gate concurrency.
- Idle time.
- Resource utilization.
Exact optimization metrics
- Proven optimum.
- Best feasible objective.
- Best valid objective bound.
- Optimality gap.
- Solver status.
- Problem size.
Repair metrics
- Repair success rate.
- Number of attempts.
- Repair runtime.
- Added makespan.
- Added movement.
- Newly introduced violations.
- Full recompilation comparison.
Modeled hardware metrics
- Gate success proxy.
- Transfer survival proxy.
- Decoherence proxy.
- Estimated aggregate log-cost.
- Sensitivity to parameter changes.
Report denominators and exact definitions.

Do not report invented fidelity values.

53. Statistical methodology
For stochastic algorithms:
- Use predefined seeds.
- Run multiple trials where feasible.
- Report the number of trials.
- Preserve unsuccessful trials.
- Report variance.
For deterministic algorithms:
- Repeat timing measurements to assess system variability.
- Distinguish cold and warm executions where relevant.
Use:
- Counts.
- Means.
- Medians.
- Percentiles.
- Standard deviations.
- Appropriate confidence intervals.
Prefer paired comparisons on identical benchmark instances.

Do not claim statistical significance from a handful of selectively chosen circuits.

54. Development versus evaluation separation
Maintain separate benchmark groups.
Development
Used to:
- Debug algorithms.
- Tune parameters.
- Improve heuristics.
- Test architecture assumptions.
Evaluation
Used for final measurements after the methodology is fixed.

Record when evaluation data has influenced implementation decisions.

If evaluation benchmarks become development benchmarks, create a new evaluation partition where feasible.

Do not pretend a repeatedly tuned benchmark set is an independent holdout.

55. Reproducibility infrastructure
Every run must create a structured evidence directory.

Example:
runs/
  run-001/
    manifest.json
    input.qasm
    circuit-ir.json
    architecture.json
    compiler-config.json
    environment.json

    candidates/
      baseline.json
      heuristic.json
      optimized.json

    validation/
      baseline-validation.json
      heuristic-validation.json
      optimized-validation.json

    traces/
      baseline-events.json
      heuristic-events.json

    solver/
      model-metadata.json
      solver-log.txt
      result.json

    metrics.json
    report.json
    report.html
Store the original architecture and normalized circuit.
55.1 Manifest
Include:
- Run identifier.
- Schema version.
- Git commit.
- Original circuit hash.
- Normalized circuit hash.
- Architecture hash.
- Schedule hashes.
- Configuration.
- Dependency versions.
- Compiler method.
- Solver status.
- Random seed.
- Hardware details.
- Artifact inventory.
- Known limitations.
Use SHA-256 or an appropriate standard for content integrity.

Do not describe an unsigned manifest as authenticated proof of origin.
55.2 Reproduction modes
Support:
- Revalidate recorded schedule.
- Recalculate recorded metrics.
- Replay recorded execution events.
- Recompile using stored configuration.
Distinguish deterministic reproduction from fresh stochastic solver execution.

Do not guarantee identical solver runtime or schedule selection across all systems.

56. CLI
Implement a clean CLI before developing a frontend.

Proposed commands:
atomroute doctor

atomroute circuit inspect examples/bell.qasm

atomroute architecture validate architectures/synthetic/zoned.json

atomroute architecture inspect architectures/synthetic/zoned.json

atomroute compile examples/bell.qasm --arch architectures/synthetic/zoned.json --method baseline

atomroute compile examples/ghz.qasm --arch architectures/synthetic/zoned.json --method heuristic

atomroute compile examples/small.qasm --arch architectures/synthetic/zoned.json --method exact

atomroute validate schedule.json --circuit input.qasm --arch architecture.json

atomroute repair schedule.json --circuit input.qasm --arch architecture.json

atomroute optimize schedule.json --objective makespan

atomroute compare --methods baseline,heuristic,exact

atomroute benchmark --suite development

atomroute benchmark --suite evaluation

atomroute visualize schedule.json

atomroute report runs/run-001

atomroute reproduce runs/run-001

atomroute evidence verify runs/run-001
These are proposed interfaces.

Keep implemented commands and documentation synchronized.
56.1 CLI requirements
- Helpful error messages.
- Machine-readable JSON output.
- Configurable verbosity.
- Output directory selection.
- Execution budgets.
- Architecture selection.
- Deterministic seed selection.
- Explicit status codes.
- Cancellation handling.
Invalid or incomplete schedules must not produce a misleading success exit status.

57. Visualization
Visualization is valuable for this project, but it must derive from the actual schedule.

Do not prioritize visual appearance before correctness.
57.1 Static visualization
Generate:
- Hardware layout.
- Zone boundaries.
- Trap locations.
- Atom identities.
- Movement paths.
- Active interaction pairs.
- Readout sites.
57.2 Timeline visualization
Display:
- Movement intervals.
- Gate intervals.
- Transfer intervals.
- Wait intervals.
- Resource activity.
- Dependency relationships.
Use Gantt-style timelines where appropriate.
57.3 Schedule animation
Implement an optional animation that:
- Replays recorded schedule times.
- Interpolates supported trajectories.
- Displays atom identities.
- Highlights active gates.
- Shows transport lanes.
- Indicates currently occupied traps.
- Displays the selected architecture.
Provide:
- Play.
- Pause.
- Step forward.
- Step backward.
- Timeline scrubber.
- Playback speed.
Animation sampling is for presentation.

The independent continuous geometry validator remains the source of correctness evidence.
57.4 Diagnostic visualization
For an invalid schedule:
- Highlight conflicting trajectories.
- Display violation time.
- Mark affected atoms.
- Display expected minimum clearance.
- Display observed minimum clearance.
- Show conflicting resource intervals.
This is particularly useful for engineers diagnosing imported schedules.
57.5 Optional dashboard
Only after the CLI and evidence pipeline are reliable, consider a lightweight local interface using FastAPI and React, or a simpler static browser application.

Use a professional scientific interface.

Avoid unnecessary gradients, glowing atoms, decorative AI graphics and fabricated performance charts.

The frontend should expose real data.

58. Reporting
Generate JSON and optional static HTML reports.

Reports should contain:
- Circuit summary.
- Architecture summary.
- Compiler configuration.
- Validation results.
- Logical semantics results.
- Schedule timeline.
- Initial and final atom positions.
- Movement statistics.
- Resource utilization.
- Execution estimates.
- Solver evidence.
- Optimization results.
- Comparison tables.
- Violation diagnostics.
- Reproduction instructions.
- Assumptions and limitations.
Escape untrusted text before embedding it into HTML.

Do not label a schedule hardware-certified.

Use wording such as:
Valid under the declared fixed-lane architecture model.
or:
Optimal for the specified discrete-time optimization formulation.

59. Testing strategy
59.1 Unit tests
Test:
- Architecture validation.
- Trap identity.
- Zone membership.
- Unit conversion.
- Circuit parsing.
- Logical gate lowering.
- Dependency graph.
- Shortest paths.
- Assignment algorithms.
- Resource reservation.
- Collision calculations.
- AOD ordering.
- Gate eligibility.
- Timing arithmetic.
- Fidelity proxy calculations.
- Objective ranking.
- Artifact hashing.
59.2 Property-based tests
Use Hypothesis where beneficial.

Examples:
- Distance symmetry.
- Nonnegative distance.
- Translation invariance of pairwise separation.
- No resource over-allocation.
- Mapping uniqueness.
- Deterministic serialization.
- Schedule shifts preserving relative dependencies when legal.
- Valid paths never contain unknown vertices.
Property-based tests supplement, but do not replace, independently reviewed fixtures.
59.3 Geometry tests
Include:
- Crossing movements.
- Parallel trajectories.
- Stationary obstacles.
- Minimum-distance equality.
- Near-boundary violations.
- Different operation start times.
- Different movement durations.
- Segment overlap.
- Zero relative velocity.
Compare analytical results with independently calculated cases.
59.4 Validator mutation tests
Take valid schedules and introduce controlled mutations:
- Change atom identity.
- Change destination.
- Remove movement.
- Move gate earlier.
- Duplicate gate.
- Remove gate.
- Shorten required duration.
- Create illegal overlap.
- Alter measurement mapping.
- Reverse AOD beam order.
- Reduce clearance.
The validator should reject the intended invalid mutants.

Include semantically equivalent or still-valid mutations as controls.

Do not assume every arbitrary modification creates an invalid schedule.
59.5 Exact solver tests
Compare small CP-SAT instances with exhaustive search.

Include:
- Feasible case.
- Infeasible case within the configured horizon.
- Multiple optimal schedules.
- Occupied destination.
- Required buffer move.
- Resource bottleneck.
- Variable-duration edge.
- Time-limit case.
Validate every extracted feasible solution independently.
59.6 End-to-end tests
Required workflow:
- Import circuit.
- Load architecture.
- Compile.
- Export schedule.
- Independently validate.
- Reconstruct logical operations.
- Compute metrics.
- Generate report.
- Reload and reproduce the result.
At least one end-to-end test must demonstrate a genuine heuristic compile.

At least one must demonstrate a genuine exact solver result.
59.7 External integration tests
Where installed:
- Run external compiler.
- Import its actual output.
- Validate supported constraints.
- Compare metrics.
- Document unsupported instructions.
Mocks alone do not establish successful external integration.

60. Continuous integration
Set up GitHub Actions incrementally.

Required jobs:
- Python formatting.
- Python linting.
- Unit tests.
- Small integration tests.
- Tiny solver tests.
- Schedule regression tests.
Optional manually triggered jobs:
- Extended benchmark suite.
- External compiler compatibility.
- Larger optimization experiments.
Avoid expensive full benchmarking on every commit.

Pin CI actions and dependencies appropriately.

Do not commit API credentials or proprietary hardware information.

61. Code quality
Python
- Use clear identifiers.
- Add public type annotations.
- Prefer small, focused functions.
- Avoid deep inheritance.
- Use typed immutable records where practical.
- Avoid global mutable state.
- Handle failures explicitly.
- Use deterministic iteration order where important.
- Keep algorithmic logic readable.
Mathematical implementation
Document:
- Units.
- Variables.
- Objective.
- Constraints.
- Approximation.
- Complexity.
- Validity scope.
For nontrivial algorithms, link relevant research.
Compiler architecture
Prefer:
- Explicit IR transformations.
- Clear input/output contracts.
- Independent validation.
- Testable passes.
- Reproducible configuration.
Avoid:
- Unnecessary microservices.
- Large agent frameworks.
- Databases without a requirement.
- Complex plugin systems before they are needed.
- Artificially inflated repository structure.
- Generic wrapper classes with no engineering purpose.

62. Git workflow
Before modifying files:
- Inspect git status.
- Inspect existing repository structure.
- Preserve unrelated user changes.
- Read AGENTS.md.
- Read the development log.
Use meaningful local commits when permitted.

Examples:
- add architecture schema
- implement circuit dependency graph
- add continuous trajectory validation
- implement sequential atom routing
- add resource reservation scheduler
- introduce exact small-instance solver
- cross-check solver with exhaustive search
- add fixed-lane architecture support
- implement schedule repair
- record benchmark results
Do not fabricate commit history.

Do not force-push or rewrite user history.

Do not push remote changes without authorization.

Respect upstream licensing.

63. First mandatory vertical slice
The initial demonstration should be a two-qubit Bell-state circuit on a synthetic zoned architecture.

Do not begin with a large QFT circuit, learned optimizer or hardware SDK integration.
63.1 Architecture
Create a small architecture containing:
- Two occupied storage traps.
- At least two interaction traps.
- Legal transport paths.
- Sufficient clearance.
- Explicit operation durations.
- A single movement resource initially.
- Supported local rotations and CZ.
All values must be labeled synthetic.
63.2 Circuit
Create a Bell circuit:
H(q0)
CX(q0, q1)
Lower to the supported native basis.

Verify the decomposition.
63.3 Compilation
Generate:
1. Required local gates.
2. Legal atom movements.
3. CZ at compatible interaction sites.
4. Remaining local gates.
5. Optional legal terminal readout.
If local gates are only allowed in a particular zone, route the corresponding atoms appropriately.

Do not omit required movements for convenience.
63.4 Independent validation
Confirm:
- Every atom identity is preserved.
- Every source and destination is legal.
- No trap is doubly occupied.
- No resource capacity is violated.
- No trajectory violates clearance.
- Every gate executes in a legal location.
- Every logical operation is present.
- Dependencies are preserved.
63.5 Semantic validation
Reconstruct the logical circuit.

Compare its unitary with the original circuit up to global phase.

For terminal measurement, separately check classical mapping.
63.6 Negative fixtures
Create:
- A schedule with an omitted CZ.
- A schedule with the wrong CZ operands.
- A schedule with a crossing movement.
- A schedule with a duplicate occupied destination.
Ensure all appropriate checks fail.
63.7 Demonstration output
Produce:
- Original circuit.
- Normalized circuit.
- Architecture JSON.
- Physical schedule JSON.
- Validation report.
- Execution metrics.
- Static layout.
- Timeline.
- Reproduction command.
Only proceed to larger circuits after this vertical slice works.

64. Phased implementation roadmap
Follow these phases in order unless a documented technical reason requires adjustment.
Phase 0 — Research and environment
Tasks:
- Inspect repository.
- Review required literature.
- Study Bloqade Lanes and MQT QMAP.
- Identify existing overlap.
- Define initial hardware abstraction.
- Select dependency versions.
- Establish project documentation.
Acceptance criteria:
- Related-work matrix exists.
- Hardware assumptions are documented.
- Dependencies are installed or blockers recorded.
- Minimal circuit import works.
Mandatory engineering review.
Phase 1 — Architecture and logical IR
Implement:
- Architecture schema.
- Trap and zone models.
- Unit representation.
- Logical gate IR.
- QASM frontend.
- Native gate lowering.
- Dependency graph.
Acceptance criteria:
- Small circuits import correctly.
- Invalid architectures are rejected.
- Unsupported gates are reported.
- Gate lowering passes small semantic tests.
Mandatory engineering review.
Phase 2 — Physical IR and emulator
Implement:
- Physical operation schema.
- Atom mapping.
- Occupancy state.
- Event processing.
- Schedule serialization.
- Timeline replay.
Acceptance criteria:
- Hand-authored valid schedules replay correctly.
- Duplicate occupancy is detected.
- Invalid transitions are rejected.
Mandatory engineering review.
Phase 3 — Independent validator
Implement:
- Temporal checks.
- Mapping checks.
- Movement legality.
- Resource checks.
- Gate legality.
- Continuous collision checking.
- Logical dependency validation.
Acceptance criteria:
- Valid fixtures pass.
- Every targeted invalid fixture fails for the expected reason.
- Endpoint-safe but crossing trajectories are rejected.
Mandatory engineering review.
Phase 4 — Baseline compiler
Implement:
- Sequential placement.
- Sequential gate scheduling.
- Shortest-path routing.
- Interaction-site assignment.
- Bell-state vertical slice.
Acceptance criteria:
- End-to-end compilation works.
- Independent validator accepts the schedule.
- Small-circuit semantic verification succeeds.
- Actual metrics are recorded.
Mandatory engineering review.
Phase 5 — Heuristic compiler
Implement:
- Ready queue.
- Gate grouping.
- Interaction-aware placement.
- Reservation-based routing.
- Parallel scheduling.
- Reuse.
Acceptance criteria:
- Multiple circuit families compile.
- Generated schedules remain valid.
- Baseline comparisons exist.
- Negative performance results are preserved.
Mandatory engineering review.
Phase 6 — Exact optimization
Implement:
- Restricted CP-SAT formulation.
- Objective and resource constraints.
- Schedule extraction.
- Exhaustive tiny-instance reference solver.
- Solver evidence.
Acceptance criteria:
- Exact solver executes.
- Feasible outputs independently validate.
- Tiny optimum agrees with exhaustive search.
- Timeouts and objective bounds are reported correctly.
Mandatory engineering review.
Phase 7 — Fixed-lane architecture
Implement:
- Lane-based architecture schema.
- Path constraints.
- Shared resources.
- Lane router.
- Lane validator.
- Optional Bloqade interoperability.
Acceptance criteria:
- Fixed-lane schedules execute in the emulator.
- Invalid lane use is rejected.
- Compatibility limitations are documented.
Mandatory engineering review.
Phase 8 — Coupled AOD subset
Implement only a clearly specified, manageable model.

Tasks:
- Row and column identities.
- Shared-axis movement.
- Beam spacing.
- Beam ordering.
- Transfer constraints.
- Dedicated tests.
Acceptance criteria:
- At least one genuine coupled movement fixture works.
- Independent arbitrary motion is rejected when inconsistent with AOD controls.
- Supported subset is explicitly documented.
If this phase is too complex for the first release, defer it without claiming full AOD support.

Mandatory engineering review.
Phase 9 — Schedule repair
Implement:
- Structured diagnostics.
- Rescheduling.
- Rerouting.
- Batch splitting.
- Bounded repair controller.
Acceptance criteria:
- Representative invalid schedules are repaired.
- The complete repaired schedule passes validation.
- Logical operation preservation is established.
- Repair failures remain visible.
Mandatory engineering review.
Phase 10 — Cost modeling and optimization
Implement:
- Timing model.
- Movement metrics.
- Survival proxy.
- Coherence proxy.
- Pareto analysis.
- Local optimization.
- Parameter sensitivity.
Acceptance criteria:
- Metrics originate from real schedules.
- Model assumptions are documented.
- Invalid candidates are excluded.
- No performance improvement is fabricated.
Mandatory engineering review.
Phase 11 — External integration
Implement selected compatible adapters.

Prefer one successful integration over four incomplete integrations.

Acceptance criteria:
- External compiler actually executes.
- Output semantics are understood.
- Compatible schedule information is imported.
- Comparison methodology is documented.
Mandatory engineering review.
Phase 12 — Research benchmarking
Implement:
- Development benchmark suite.
- Evaluation benchmark suite.
- Exact-versus-heuristic experiments.
- Reuse experiments.
- Repair experiments.
- Scaling analysis.
- Sensitivity studies.
- External baseline comparison.
Acceptance criteria:
- Real measurements exist.
- Timeouts and failures are included.
- Assumptions are consistent.
- Conclusions reflect actual results.
Mandatory engineering review.
Phase 13 — Release engineering
Implement:
- Reliable CLI.
- Installation guide.
- Examples.
- Static report.
- Optional visualization.
- Evidence manifest.
- Reproduction commands.
- Technical report.
- CI configuration.
Acceptance criteria:
- An independent developer can run the minimal example.
- Published results are traceable.
- Claims match implemented capabilities.
- Known limitations are visible.
Conduct final engineering audit.

65. Mandatory milestone review format
At every checkpoint, record:
Milestone
Current phase and completed scope.
Objective
What was supposed to be implemented?
Actual implementation
What actually exists?
Files modified
Identify meaningful source changes.
Research conducted
List relevant papers, documentation and upstream code inspected.
Commands executed
Record installation, test and experiment commands.
Actual results
Report:
- Passed tests.
- Failed tests.
- Invalid schedules.
- Timeouts.
- Unexpected behavior.
- Solver outcomes.
Mathematical review
Check:
- Units.
- Objective function.
- Constraints.
- Geometry.
- Time semantics.
- Lower bounds.
- Optimality claims.
Hardware-model review
Check:
- Architecture assumptions.
- Transport restrictions.
- Gate semantics.
- Spectator rules.
- Unsupported behavior.
Independent validation review
Can the compiler bypass the validator?

Can the optimizer silently change the architecture?

Does validation reconstruct state correctly?
Research comparison
Does current prior work require a change in direction?
Technical debt
Identify unnecessary abstractions or fragile code.
Requirements status
Mark each relevant requirement:
- Complete.
- Partial.
- Blocked.
- Not started.
Next decision
Select:
- Proceed.
- Repair current implementation.
- Conduct additional research.
- Record blocker and proceed with independent work.
Do not simply write that everything looks good.

Use actual engineering evidence.

66. Final repository deliverables
Software
- Installable AtomRoute package.
- Circuit frontend.
- Logical IR.
- Hardware architecture schema.
- Physical schedule IR.
- Baseline compiler.
- Heuristic compiler.
- Exact small-instance solver.
- Independent schedule validator.
- Physical execution emulator.
- Logical semantics verifier.
- Schedule repair engine.
- Cost-model subsystem.
- Benchmark runner.
- Reproducibility system.
- Selected external adapters.
- Visualization where completed.
Research assets
- Synthetic architecture fixtures.
- Literature-derived architecture configurations where available.
- Original benchmark circuits.
- Public benchmark adapters.
- Invalid schedules.
- Exact optimization instances.
- Reference schedules.
- Raw experiment outputs.
- Analysis scripts.
- Benchmark plots.
Documentation
- Technical README.
- Architecture guide.
- Mathematical model.
- Hardware-model specification.
- Validation methodology.
- Installation guide.
- Benchmark methodology.
- Related work.
- Limitations.
- Reproduction instructions.
- Contribution guide.

67. Technical report
Prepare a credible technical report after actual experiments exist.

Suggested structure:
1. Abstract.
2. Introduction.
3. Motivation.
4. Neutral-atom architecture background.
5. Related work.
6. Problem formulation.
7. Hardware abstraction.
8. Logical and physical IR.
9. Placement and scheduling.
10. Transport planning.
11. Independent validation.
12. Exact optimization formulation.
13. Heuristic optimization.
14. Schedule repair.
15. Cost model.
16. Experimental setup.
17. Results.
18. Ablation studies.
19. Limitations.
20. Future work.
21. References.
22. Reproducibility appendix.
Include mathematical definitions and actual benchmark tables.

Do not write unsupported conclusions before running experiments.

68. Prohibited development practices
Never:
- Fabricate compiler results.
- Fabricate solver results.
- Invent physical hardware specifications.
- Claim actual quantum hardware execution without evidence.
- Count invalid schedules as successful compilations.
- Ignore failed or timed-out experiments.
- Treat atom motion as a logical SWAP gate.
- Ignore spectator effects while claiming global-gate correctness.
- Treat arbitrary atom trajectories as valid coupled AOD motion.
- Check only endpoints and claim continuous collision safety.
- Report feasible solver output as optimal.
- Claim infeasibility beyond the encoded model and horizon.
- Treat statevector agreement on one input as general equivalence.
- Treat a scalar noise proxy as measured quantum fidelity.
- Compare incompatible compiler metrics without qualification.
- Alter hardware constraints to make a candidate pass.
- Claim QuEra, Pasqal or another vendor officially supports AtomRoute without evidence.
- Use mock external compiler responses as benchmark data.
- Claim algorithmic novelty without comprehensive prior-work analysis.
- Hide unsuccessful optimizations.
- Add unnecessary code to increase repository size.

69. Official documentation
Use current versions of these resources:

Qiskit:

https://quantum.cloud.ibm.com/docs/en/api/qiskit

OpenQASM:

https://openqasm.com/

OR-Tools:

https://developers.google.com/optimization/cp/cp_solver

NetworkX:

https://networkx.org/documentation/stable/

SciPy:

https://docs.scipy.org/doc/scipy/

MQT QMAP:

https://mqt.readthedocs.io/projects/qmap/en/stable/

MQT QCEC:

https://mqt.readthedocs.io/projects/qcec/en/stable/

Bloqade:

https://bloqade.quera.com/

Bloqade Lanes:

https://github.com/QuEraComputing/bloqade-lanes

ZAC:

https://github.com/UCLA-VAST/ZAC

Consult maintained source code and release-specific documentation when APIs differ.

70. Success criteria
A credible first release should demonstrate:
- Genuine compilation of small quantum circuits.
- Explicit hardware architecture modeling.
- Correct atom identity and occupancy tracking.
- Independent schedule validation.
- Continuous trajectory collision detection.
- Logical gate preservation.
- Exact optimization on small instances.
- Scalable heuristic scheduling.
- Reproducible execution metrics.
- Honest comparison with relevant baselines.
- Documented hardware-model limitations.
A strong subsequent release may demonstrate:
- Fixed-lane interoperability.
- A supported coupled-AOD subset.
- Diagnostic-driven repair.
- Exact-versus-heuristic optimality analysis.
- Useful contributions to existing open-source compiler ecosystems.
- Reproduction by an independent researcher.
Do not force a predetermined speedup or fidelity improvement.

A valid compiler with negative optimization results can still provide meaningful engineering value.

71. Immediate starting instructions
Begin now.

Your first task is not to generate the entire repository.

First:
1. Inspect the current repository and development environment.
2. Save this master specification in docs/MASTER_SPEC.md.
3. Create a concise AGENTS.md.
4. Research the listed papers and maintained compiler implementations.
5. Build the related-work feature matrix.
6. Define the smallest defensible neutral-atom hardware abstraction.
7. Document mathematical and hardware assumptions.
8. Select compatible dependency versions.
9. Create the incremental implementation roadmap.
10. Implement the architecture schema.
11. Implement basic quantum circuit ingestion.
12. Begin the two-qubit Bell-state vertical slice.
After these initial tasks, stop feature implementation and perform the first structured engineering review.

Read this specification again.

Inspect the source code.

Run actual tests.

Manually inspect the generated schedule.

Research unresolved technical uncertainties.

Correct any foundational problems.

Then continue to the next phase.

Repeat this process throughout development.

If a session ends, record exactly what was accomplished, which tests were executed, what remains blocked and the next actionable task.

Build a real quantum compiler engineering system, not the appearance of one.

Correctness first. Optimization second. Experimental evidence always.





5. What the completed AtomRoute project should demonstrate
I would make the following four demonstrations the centerpiece of your eventual GitHub README and technical outreach.
Demo 1 — A genuinely compiled quantum circuit
Bell-state circuit: simple enough to independently verify, yet sufficient to demonstrate gate lowering, atom transport, entanglement and readout.
Circuit parsing and native gate decomposition

Physical routing and scheduling

Independent constraint validation

Logical equivalence and measurement mapping

Target demonstration, not completed results.
Demo 2 — A validator that catches subtle movement violations
This is potentially your strongest demonstration for compiler engineering teams.
Invalid schedule

Trajectory collision
Distinct endpoints do not guarantee safe movement.

Repaired schedule

Conflict rescheduled
Execute separately, after verifying full trajectory clearance.


This gives you something concrete to discuss with QuEra's compiler engineers: not just a scheduler, but a system capable of identifying why a particular schedule is illegal.
Demo 3 — Exact versus heuristic optimization
Your experimental report should eventually show comparisons similar in structure to the following.
Small-instance optimality analysis
Hypothetical values illustrating the intended outputSequential baseline

140 ticks




Greedy heuristic

112 ticks




Reuse-aware heuristic

96 ticks




Exact optimum

90 ticks





Heuristic overhead relative to optimum6.7%

Reduction from sequential baseline31.4%



The objective is not to achieve these particular numbers. It is to establish measurable performance relative to independently validated reference solutions.
Demo 4 — Hardware architecture comparison
Idealized movement
Direct geometric transport where permitted.
Fixed-lane movement
Transport follows allowed lane connections.


Compare actual movement distance, resource conflicts, transfer requirements and execution duration across explicitly defined hardware models.

6. Suggested development priorities
1

Research and foundations
Architecture models, quantum circuit IR and mathematical constraints

15%


2

Validation and simulation
Physical schedules, continuous geometry and semantic checking

25%


3

Compiler algorithms
Placement, routing, scheduling and qubit reuse

25%


4

Exact optimization
CP-SAT, exhaustive cross-checking and optimality analysis

15%


5

Research engineering
Fixed-lane integration, repair, benchmarking and release

20%


Suggested effort allocation, not current project progress.
7. How AtomRoute complements your existing portfolio
Project	Core expertise demonstrated
Adaptive QEC Stack	Quantum error correction and decoder evaluation
Backline QEC Routing	Decoder orchestration and latency constraints
SiliconProof	Formal verification, RTL design and semiconductor engineering
AtomRoute	Quantum compilers, computational geometry and constraint optimization

The combination of SiliconProof and AtomRoute is particularly interesting because both projects emphasize an independently enforced correctness boundary, but apply it to completely different hardware systems.

SiliconProof verifies whether generated digital hardware satisfies an approved contract. AtomRoute verifies whether compiled quantum operations satisfy both logical semantics and physical execution constraints.

That gives you a coherent specialization in verified, hardware-aware compiler and systems engineering.

One limitation of this specification is that commercial neutral-atom devices have hardware control details and calibration parameters that may not be publicly available. I have therefore chosen explicit synthetic architectures and documented literature-derived abstractions for the initial implementation, with real SDK interoperability as a later milestone.

My strongest recommendation is to make the independent schedule validator, exact reference solver and optimality-gap experiments the central pieces of AtomRoute. Those are the components most likely to make this project technically interesting to an actual quantum compiler engineer, rather than merely another quantum computing enthusiast.
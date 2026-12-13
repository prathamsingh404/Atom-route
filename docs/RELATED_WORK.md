# Related work and comparison contract

A question mark means unverified in this review, including licensing. It never
implies absence. E means exact for the named problem only. V concerns independent
validation, C continuous pairwise clearance. Metric names describe upstream
evaluations, not reproduced scores. Links to source trees identify implementation
opportunities. Paper metadata and experiment implications are in [the log](RESEARCH_LOG.md).

|Work and artifact|Input and model|Placement, movement and scheduling|C / E / V|Costs, exchange and replication|
|---|---|---|---|---|
|[ZAC](https://github.com/UCLA-VAST/ZAC) BSD-3|circuits, zoned arrays|reuse between entangling stages, placement and AOD scheduling|? / ? / ?|fidelity proxy, ZAIR, example configs|
|[Atomique](https://hanlab.mit.edu/projects/atomique) ?|gates, multiple arrays|frequency cut, load balancing and parallel router|? / ? / ?|depth and two-qubit counts, paper benchmarks|
|[Enola](https://github.com/UCLA-VAST/Enola) BSD-3|interaction graphs, DPQA|edge coloring for commuting pairs, annealing, independent move sets|? / near-optimal stages / ?|simulator and instruction generator|
|DasAtom ?|circuits, mobile arrays|executable partitions, shuttle between embeddings|? / ? / ?|QFT modeled fidelity, paper|
|OLSQ-DPQA ?|graphs, overlapping arrays|joint SMT layout and stage decisions|? / depth / ?|stage and gate counts, paper|
|[ZAP](https://github.com/BAQIS-Quantum/neutral-atom-compilation) MIT|circuits, zones|greedy placement, staged AOD routing with conflict controls|? / ? / ?|configuration JSON and runtime experiments, layered hooks fall back|
|Hub-assisted ?|circuits, custom layouts|empty waypoint or logical swap per gate|? / ? / ?|time and proxy ablations|
|ARGON ?|circuits, reconfigurable|layout library and learned temporal scoring|? / ? / ?|routing and compilation experiments|
|NEAT code linked by paper, license ?|circuits, staggered arrays|incremental cost, partial moves, parallel gates|? / ? / ?|duration, compile time, log fidelity|
|NAKO artifact rights ?|constructed circuits, staged DPQA|constructive placement and reference movement|? / conditional targets / reference|stage, interval and movement gaps|
|NA-MLIR ?|circuits, SLM and AOD|agent proposals, explicit transfers and gates|? / ? / deterministic checks|dialect, paper evaluation|
|[Bloqade Lanes](https://github.com/QuEraComputing/bloqade-lanes) Apache-2.0 with LLVM exceptions|physical IR, ArchSpec|addressed traps and fixed paths|? / ? / bytecode checks|SDK, distinct instruction semantics|
|[MQT QMAP](https://github.com/munich-quantum-toolkit/qmap) MIT|MQT IR, zoned|aware or agnostic, strict or offset routing|? / ? / ?|NAViz, compiler stats and examples|
|AtomRoute v1 target|RX RZ CZ, terminal measurement|directed primitives, explicit timed replay|linear / serial discrete / replay|synthetic ns, hashes, JSON|

The overlap is substantial. Validation, architecture-specific IR, reuse and exact
optimization all have precedents. A useful experiment holds native gates and
placement fixed, diagnoses violations on the same trace, and reports restricted
bounds with that trace. No priority or novelty claim follows from this matrix.

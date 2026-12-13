# From circuit to a decision

[Hardware](HARDWARE_MODEL.md) · [Mathematics](MATHEMATICAL_MODEL.md) · [Verification](VALIDATION.md)

The library has two entry routes. A compiler receives trusted hardware and a
normalized circuit and returns a replayed schedule or fails. An auditor can
supply an arbitrary physical JSON document with the original inputs. Both use
the same acceptance function.

```mermaid
flowchart LR
 Q[QASM or QuantumCircuit] --> F[frontend.lower]
 F --> C[Circuit]
 H[Hardware] --> P[Planning]
 C --> P
 P --> S[Schedule]
 X[External JSON] --> S
 H --> V[Independent replay]
 C --> V
 S --> V
 V -->|invalid| R[Repair proposals]
 R --> S
 V -->|valid| U[Logical reconstruction]
 U --> M[Metrics and evidence]
```

## Reading the implementation

|Directory under src/atomroute, or module|Contract|
|---|---|
|core, hardware, physical|Strict Pydantic records, immutable field bindings, sorted canonical JSON and SHA-256. Treat nested dictionaries as read-only.|
|frontend|Gate-by-gate basis translation with Qiskit, level 0 and no coupling map. Keep original instruction number on every emitted operation.|
|compiler, routing|Serial shortest paths with alternative pair orientations. A direct edge at the speed lower bound avoids a graph search.|
|placement, heuristic, parallel|Weighted interactions, ready queue, site preparation, retention and conservative time batches.|
|exact, exhaustive|Event-state flow solver and independent prefix enumeration.|
|replay, geometry, validation|Rebuild transitions, calculate continuous minima and check gate correspondence. No planner imports.|
|aod, profiles, corridor|Synthetic machines, synchronous beam rules and explicit portability test. Beam verification reads the IR without invoking the transfer builder.|
|repair, metrics, optimize|Generate bounded changes, measure replayed candidates, accept strict improvement.|
|qmap|An isolated optional compiler process and a deliberately narrow NAViz reader.|
|workloads, benchmark, evidence|Generate inputs, store per-attempt evidence and check bytes.|
|pipeline, visual, report, cli|Bundle the original input, state model, traces, metrics and offline HTML.|

## Data contracts

Use the generated [JSON schemas](../architectures/schemas/) for field discovery.
Cross-field checks require the Python models. JSON object keys identify unique
sites and zones. IDs must be stable across the whole run. Submit only one value
per JSON key. A logical gate has an integer ID, operands, radians, bits,
predecessors and source index. The last operation on each touched wire becomes
a predecessor. A barrier synchronizes its operands and consumes a declared
duration. Lifetimes report first and last native references. All atoms remain
present for the whole run.

A schedule maps logical index to atom index with `mapping`, then atom index to
trap key with `initial`. A move references its trajectory by the ordered endpoint
pair. Gate resources and predecessor IDs are resolved from the two trusted input
records. A transfer has no independent coordinate. Load and unload occur at the
held site adjacent to the move. An omitted interval means idle time. Explicit
waits occupy their atoms. Method, producer, seed and options are descriptive.
The schedule digest serves as its content identifier.

## Search and failure

The baseline assigns sorted storage sites, runs native gates in order, and
returns both CZ atoms to their individual homes. A local gate with no permission
at the current site triggers routing. The greedy planner assigns sites by
weighted degree and neighbor affinity, followed by minimum-cost assignment to
storage. The surrogate uses nearest interaction distance weighted by degree
plus a small storage-order displacement. It ignores coupled motion.

Ready wires are already disjoint by construction. Matching and exhaustive
logical subsets therefore usually add no benefit. A second pass checks resource
counts and physical targets. It ranks retention, remaining critical duration,
estimated access distance and stable gate ID. Lookahead is a count of ready
entries, not arbitrary future layers. It keeps eligible operands for the next
ready CZ, releases competing occupants, and tries both routing orders. A failed
retention attempt may still incur extra motion. No score improvement is
guaranteed. The batch pass packs neighboring moves, reserves both endpoints and
all controls until the slowest finishes, and checks the stationary tail.
Multi-leg moves often prevent batching.

Routing caches each edge's stationary conflict set within one graph. Tests for
occupied traps still run on every path lookup. Changing hardware requires a
new graph. Dijkstra runs on the available directed graph with positive integer
weights. Collective deadlock, an invalid proposal, or a search budget expiration
is not a proof of physical infeasibility.

Repair begins with the first issue. It tries moving one conflicting operation
later, inserting idle time and shifting subsequent operations, restoring
transfers, changing the destination, replacing an edge or exchanging two
destinations. The window caps delay and change in span. Unrelated suffix
operations may also shift. Every trial is replayed from time zero. Missing
logic is never synthesized. Optimization explores up to twelve placement and
lookahead configurations under fixed inputs and a wall budget. Every valid
candidate gets a metric vector and a recorded decision.

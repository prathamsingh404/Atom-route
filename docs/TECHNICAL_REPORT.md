# AtomRoute technical report

**13 December 2026 · v0.1.0 · CPU experiments with synthetic timing**

## Abstract

This study asks whether independent replay can distinguish useful transport
optimizations from illegal or incomparable ones. We compiled static circuits
to persistent atom identities, checked piecewise-linear motion continuously
and compared a serial scheduler, a ready-front heuristic and a restricted
CP-SAT reference. All 39 family runs passed. Keeping atoms at interaction
sites reduced distance in several cases but sometimes lengthened the
schedule. On the initial geometry all 12 scaling attempts above 32 wires
failed. A separate layout and cached path checks enabled 12 validated
64- and 100-wire runs. These are compiler measurements and modeled durations.

## Motivation, mechanism and prior work

An atom carrying a logical state may move through a region occupied by
spectators. A legal endpoint assignment says little about what happens between
events. Static trap support, Rydberg interaction eligibility, illumination
and AOD beam ordering constrain different parts of a trace. This motivates
separate checks instead of one connectivity graph or one radius.

[ZAC](https://arxiv.org/abs/2411.11784) motivates retention.
[OLSQ-DPQA](https://arxiv.org/abs/2306.03487) motivates narrow exact models.
[NAKO](https://arxiv.org/abs/2610.39296) motivates matched references and
diagnosis. [NA-MLIR](https://arxiv.org/abs/2612.12096) and Bloqade already
address verification. See [the matrix](RELATED_WORK.md) and
[annotated references](RESEARCH_LOG.md) for architecture experiments,
other compilers and the boundaries of the literature review.

## Method

For hardware H, circuit C and timed instructions S, first require that
reconstruction V(H,C,S) succeeds. For a given legal solution space minimize
maximum finish minus minimum start. A logical-to-atom bijection remains
constant. Each movement changes only the position of one atom. A CZ reserves
two eligible atoms, and all predecessor finish times must precede its start.
The [hardware model](HARDWARE_MODEL.md) fixes resource capacities and controls.

Qiskit lowers individual instructions into RX, RZ and CZ. Per-wire chains
permit independent work to overlap. The baseline follows program order, selects
nearby sites and returns each pair to storage. The heuristic builds a weighted
interaction graph, assigns storage, prepares ready groups, retains selected CZ
operands and coalesces moves with compatible reservations. Dijkstra excludes
occupied destinations and blocked segments. Independent event reconstruction
checks the minimum squared separation at the clamped stationary time on each
overlap. The [implementation map](ARCHITECTURE.md) and [validation procedure](VALIDATION.md)
give the exact acceptance order.

The serial reference selects a Boolean unit flow in (placement, prefix)
space with integral times, positive action costs, fixed home return and
horizon H. Small uniform-cost search instead replays candidate prefixes.
Repair applies bounded first-fault edits followed by full replay. Synthetic
score is exp(−L) for additive log penalties. See the
[mathematical model](MATHEMATICAL_MODEL.md) for constraints and counting rules.

## Setup and denominators

AMD Ryzen 7 260, Windows, 16 logical CPUs, Python 3.11.16, Qiskit 2.6.3,
OR-Tools 9.15.6755, one CP-SAT worker. The [protocol](EXPERIMENTS.md)
preceded collection. Planning seconds include the first required validation.
The second validation is measured separately. Total pipeline seconds in the
benchmark include input construction and storage overhead. Wall times vary.
The ns and µm columns are calculated from synthetic physical instructions.
A physical execution was never submitted.

|Panel|Total|Outcomes|
|---|---:|---|
|Development|6|6 valid|
|Evaluation, internal planning|108|93 valid, 13 failed, 2 unknown|
|Evaluation, repairs|4|2 repaired, 2 unresolved|
|Evaluation, QMAP|6|6 partial imports|
|Exploratory layout plus extended solve|13|10 valid, 3 timeouts|
|Exploratory cached planner|12|12 valid|

The 108 planning attempts include one intentionally exhausted budget and a
deliberately narrow beam-spacing test. The aggregate success fraction is not
an estimate of a production success rate.

## Family panel

Six wires except five for increment, two interaction pairs and two movers.
Each cell is one validated duration in ns. The native input and architecture
match across each row.

|Circuit|Serial|Heuristic|Heuristic without reuse|
|---|---:|---:|---:|
|GHZ|200|116|116|
|Line graph|180|109|96|
|Grid graph|242|142|150|
|Star|196|134|110|
|QFT|1677|942|942|
|Increment|2351|1600|1590|
|QAOA line|433|264|264|
|QAOA grid|591|352|352|
|QAOA regular|797|498|491|
|Repeated chain|312|125|184|
|Sparse|204|130|114|
|Dense|368|217|237|
|Repeated pairs|184|72|106|

![Modeled schedule duration and distance relative to serial](../results/families.png)

Reuse lowered duration on four workloads, raised it on five and tied on four.
On the star, distance fell from 293.43 to 235.49 µm while time rose from
110 to 134 ns. Retention changes which transports can overlap. On the repeated
chain both costs fell, from 522.07 to 190.94 µm and 184 to 125 ns. Higher
gate concurrency does not guarantee less travel. For QAOA grid the heuristic
traveled 847.12 µm compared with the baseline's 736.94.

## Exact comparisons

The following CZ-only schedules have identical native order, initial storage,
one serial action at a time and final home return. Solver horizon is 200 ns.
The heuristic column disables grouping and parallel transport.

|Input|Baseline ns|Serial reuse ns|5 s CP-SAT|Extended result|Heuristic excess|
|---|---:|---:|---|---|---:|
|Repeated pair, 2|48|28|Optimal 28|—|0%|
|Chain, 3|112|56|Optimal 56|—|0%|
|Chain, 4|200|84|Unknown|Optimal 84|0%|

The last result required a separate 60 s budget, with 26.27 s in the solver
and 2520 states. These tiny structured examples are favorable to retention.
They do not establish optimality for arbitrary inputs. [Single CZ](../results/exact/solver.json)
has objective and bound 24 ns. Enumeration also gives 24, rejects 23 and
agrees at 26 with a required buffer. Bell's 42 ns serial optimum can coexist
with a 37 ns one-mover heuristic because the latter overlaps local gates.

## Ablations and sensitivity

On the eight-wire repeated chain the default was 204 ns. Sequential placement
gave 200, disabling transport overlap gave 224, and disabling retention or
setting lookahead to zero gave 328. Removing grouping, critical priority or
access-distance priority individually left 204 unchanged. Random seeds
11, 23 and 47 gave 186, 206 and 220 ns, mean 204 and sample SD 17.09.
No removal disabled safety checks.

For six-wire repeated pairs, one versus two interaction pairs gave 276 versus
128 ns at 1000 nm/ns and 92 versus 44 at 4000 nm/ns. More sites change geometry
as well as capacity. On two-wire AOD pairs, increasing transfer duration from
2 to 5 ns or CZ from 4 to 10 ns raised 26 to 38 ns. Raising minimum beam
spacing to 4500 nm failed against a 4000 nm column gap. Rescoring the original
schedule with transfer success 0.95 instead of 0.999 changed its synthetic
score from 0.9684 to 0.6476. The coherence and spectator sweeps had no effect
because that trace had no idle or spectator time.

## Portability, diagnostic repair and external baseline

|Repeated pairs|Ideal ns / µm|Lane ns / µm|Coupled ns / µm|
|---|---:|---:|---:|
|2 wires|18 / 40|32 / 40|26 / 40|
|4 wires|46 / 115.47|88 / 127.05|62 / 115.47|

All four direct transfers of the two ideal schedules to the other models
failed. Recompiling each succeeded. Missing edges and explicit transfers
explain the incompatibilities. Lane serialization and separate timing
rounding matter even at identical distance.

Repairs succeeded for crossing and duplicate destinations. The crossing
repair changed both destinations after delaying a move failed downstream.
Measured repair times were 6.17 and 2.89 ms versus 1.04 and 0.71 ms for
regenerating the baseline. Local repair was slower on both successful tiny
cases. The controller did not restore the omitted CZ or change the operand
order. This test has four deliberate faults and does not estimate general
repair probability.

|Public CZ case|QMAP aware stages / µm|QMAP agnostic stages / µm|Internal synthetic ns|
|---|---:|---:|---:|
|parallel|1 / 2359.42|1 / 1595.95|1874|
|sequential|31 / 1606.85|31 / 1606.40|3489|
|two_layer|2 / 2944.71|2 / 2449.60|3815|

The two external modes use the same guide configuration and original circuits.
Imported path sums are computed from discrete NAViz waypoints. The internal
column is on a different geometry and clock. No cross-compiler ranking follows.
[External checks and limitations](EXTERNAL.md) describe the partial audit.

## Scaling and failure analysis

Each scaling cell has three in-process trials. On the original graph all
18 attempts through 32 wires passed. The remaining 12 failed. For example,
the return from i000 to s050 passes about 99.969 nm from occupied interaction
site i001. A direct diagnostic rerun confirmed this blocker. The segment from
(0,10000) to (400000,0) misses (4000,10000) by less than the required 100 nm.
Other pair orientations can also fail, so no feasibility conclusion follows.

Two additional buffer rows separate departure from horizontal travel. The
first follow-up passed nine of twelve scaling trials. All 100-wire repeated
pair attempts timed out. Profiling a 32-wire case showed 607192 stationary
obstacle evaluations. A graph-local exclusion cache reduced this to 35298.
The independent checker still evaluates physical trajectories.

|Buffered graph|Old median s|Cached median s|Cached sample SD s|Modeled ns|
|---|---:|---:|---:|---:|
|64 repeated pairs|5.461|0.380|0.062|31698|
|64 star|3.652|0.272|0.002|16520|
|100 repeated pairs|3 timeouts|0.784|0.047|78318|
|100 star|10.664|0.609|0.014|40208|

These follow-ups were motivated by failures and used a different topology
from the original panel. The before/after cache comparison uses the same
buffered graph. No failed trial was replaced. See the [statistics](../results/statistics.json)
for first runs, descriptive percentiles and all denominators.

## Limits, next experiments and reproduction

Prioritize a broader serial reference panel with nonzero heuristic gaps,
less conservative batch packing, asynchronous beam controls and a verified
external translation. Avoid generalizing from three timing repeats. More
details are in [limitations](LIMITATIONS.md) and [known issues](KNOWN_ISSUES.md).

Use [installation](INSTALLATION.md) and [reproduction](REPRODUCTION.md).
The principal raw records are [development](../results/development/rows.json),
[evaluation](../results/evaluation/rows.json), [exploratory](../results/followup/rows.json)
and [cached](../results/cached/rows.json). Each panel's manifest records its
source revision. The scripts audit the result objects before plotting.

# Model

Time is integral ns. Resource intervals include the start and exclude the
end. Replay completions before starts. For each logical wire preserve a chain
of native gates including barriers. Motion acts as identity. At most one atom
may occupy any trap. Reserve destinations until arrival. Compare squared integer
distances or rational minima with inclusive bounds, without geometric epsilon.
For relative displacement r and velocity v minimize ||r + vt||² on each common
interval at clamp(−r·v / ||v||²) or an endpoint when v is zero.

## Timing and geometry

For distinct integer sites at squared separation D and positive integer
speed s in nm/ns, minimum time is 1 + floor(isqrt(D−1)/s) ns, equal to
ceil(sqrt(D)/s). The excess lies in [0,1) ns. The schema checks D ≤ (sT)².
Python integers and fractions avoid overflow and tolerance adjustments for
ordinary model geometry. Metric conversion uses floating point and divides
nm by 1000. Each motion leg is compared at overlapping event boundaries
including both endpoints. For a point x and segment from p to q use the
projection onto q−p. In the interior compare the squared 2D cross product
to clearance squared times squared segment length. Constant relative
velocity zero needs one endpoint. The continuous minimum applies only to
piecewise-linear controls.

## Exact problem

Let P be an injective vector of atom sites. State u = (P,i) means exactly the
first i native instructions have completed. The start is (home,0), and the
goal is (home,G). Home is sorted storage. One serial action at a time either
moves one unmeasured atom on an enabled edge with a vacant target, clearance
and destination capacity, or executes the next eligible gate. Both endpoints
of a move are unavailable to other actions for its full integer duration.
This gives a finite event-expanded network. No separate transit vertex is
needed because nothing can interleave with a traversal. Measurement consumption
is determined by the prefix. Time-invariant constraints and nonnegative cost
allow removal of waits and cycles without harming the optimum.

For each arc e=(u,v) use Boolean bₑ and duration dₑ. For each node assign an
integer arrival label tᵤ in [0,H]. Require

* outgoing minus incoming selected flow equals the source indicator minus
  the sink indicator, and at most one outgoing choice,
* t_start = 0 and bₑ implies tᵥ = tᵤ + dₑ,
* t_goal = Σ dₑ bₑ, minimizing this same sum.

Positive duration prevents selected cycles. Unit flow therefore describes
one connected path. Conversely a simple feasible serial path induces these
assignments, giving exactness within the declared scope. The redundant sum
gave a much stronger relaxation on Bell. CP-SAT uses one worker, finite
horizon up to 10⁹ ns, up to eight atoms, 50 native instructions and a default
4000-state construction cap. With S sites and n atoms the loose state bound
is (G+1) S!/(S−n)!. Capacity and accessibility usually prune it. Model
construction or solver timeout can yield UNKNOWN. MODEL_INVALID and execution
errors confer no bound. INFEASIBLE applies only to this graph and horizon.
A feasible incumbent is independently replayed before publication. At U>0
solver gap is (U−L)/U. At U=0 nonnegative cost establishes zero gap. A
heuristic excess uses (M−OPT)/OPT for a matched positive optimum. Report no
excess for unmatched scheduling policies.

Independent uniform-cost enumeration tries complete serial prefixes and checks
them with replay. The first cost reaching a given (P,i) dominates later
arrivals because availability has no external time dependence. Tiny-instance
limits are three atoms, seven traps and sixteen native gates. This is separate
from solver arc construction. Critical-path length and ceil(total required
gate-kind duration / capacity) lower-bound any schedule. Maximum CZ incidence
bounds the number of disjoint entangling stages. These are separate bounds.

## Metrics and synthetic score

Span is maximum finish minus minimum start, zero for empty schedules. Count
each physical move once. A batch means a distinct start time for moves.
Transfers count per-atom load and unload operations. CZ stages count distinct
CZ starts. Gate concurrency includes measurement, excludes barriers, and uses
the integral of active gates over span for its mean. Utilization divides
resource time by capacity times span. Interaction utilization counts held
atom-time only. Idle includes explicit waits and all unused atom-time over
the span, including post-measurement holding. Spectator time counts
nonparticipants held in interaction zones during any active CZ. Idle and
spectator terms describe separate synthetic effects.

For gate or transfer class k with assumed success pₖ and count nₖ,

    L = −Σ nₖ log pₖ + α distance_um + idle_atom_ns / T + β spectator_atom_ns
    score = exp(−L)

Default parameters are in [cost.json](../examples/cost.json). α has units
µm⁻¹, T ns and β ns⁻¹. Local pulses share a coefficient. CZ, readout, and
transfer have separate factors. Loss applies per traveled distance only.
A used class with zero success yields score zero and a null log-cost. A zero
count contributes zero regardless of its coefficient. Retain finite log-cost
when the exponential underflows. The factors assume independent mechanisms.
No stochastic noise channel, calibrated survival or quantum fidelity is implied.

Pareto filtering requires the same architecture, circuit and cost hash.
Dominance is componentwise no worse and strictly better in at least one
coordinate. Missing coordinates and nonvalid trials are excluded.

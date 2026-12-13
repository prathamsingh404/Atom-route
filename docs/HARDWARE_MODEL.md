# Hardware contract

Start with four synthetic traps on a Cartesian plane in integer nm. Two
storage traps hold persistent atom IDs. Two interaction traps admit a local CZ.
A declared directed edge means constant-velocity motion over an exact positive
integer ns interval. A single mover serializes Bell transport. There is no
implicit permutation, loading, noise, global rotation or SDK certification.
Architecture inputs own all capacities, eligibility, exclusion and timing.

## Version 1

[Example](../architectures/synthetic/bell.json) · [Structural schema](../architectures/schemas/hardware.schema.json)

The Bell fixture puts storage at (0,0) and (4000,0), and interaction sites
at (0,10000) and (4000,10000) nm. There is no laser model. Storage allows
local RX, RZ and measurement. Interaction permits RX, RZ and CZ. The zone's
gate list is an upper bound on per-site support. The default examples allow
terminal measurement in storage. A separate readout zone is legal if the
graph and gates permit it. A measured atom remains physically present.
Synthetic gate durations in ns are RX 2, RZ 1, CZ 4, measurement 3 and
barrier 1. Speed is 2000 nm/ns, a deliberately compact artificial clock.
Never treat any of these numbers as a vendor parameter.

* Clearance of 100 nm applies to every pair of atoms at every instant.
* CZ requires an interaction zone at both sites and at most 4500 nm separation.
  Other atoms, including operands of simultaneous gates, must be at least
  5000 nm from each CZ participant. Motion during any CZ is forbidden.
  No residual interaction is modeled outside exclusion. Gates are local.
* A zone's occupied and inbound sites jointly consume capacity. A site
  unavailable at construction or an edge disabled by mask cannot be used.
  Connectivity is directed. Trap keys have no geometric meaning. A path
  through a buffer comprises separate physical moves.
* A resource key denotes capacity in simultaneous instructions. Movement
  reserves move and each edge control. Local gate resources are per kind,
  not one shared laser. An explicit wait blocks the atom. There is no
  settling overhead unless included in the input duration. Motion itself
  remains affine throughout the whole declared interval.

|Profile|Allowed motion|Transfer and coupling|
|---|---|---|
|discrete|listed directed straight legs|independent, declared controls|
|geometric|same validator with every ordered trap pair in the supplied ideal fixture|independent, limited to the convex envelope of listed coordinates|
|lane|one named lane per directed leg, shared controls, explicit buffer waypoints|no trapping-mechanism change in this synthetic lane profile|
|aod|listed linear legs with synchronous blocks|one aligned load and unload per atom per leg|

For AOD the architecture fixes (column, row) IDs by atom. Only loaded
intersections are mobile. Empty Cartesian intersections have no assigned atom.
A block begins with all loads, followed immediately by equal-duration motion
and all unloads. Transfers take the architecture's transfer duration and
are co-located with the held endpoint by definition. There is no independent
offset field, so tolerance is exactly zero. Other operations cannot overlap
the block. Independently check both endpoint gaps for each shared or ordered
axis. Between endpoints each difference is affine, hence stays within those
bounds. Inactive beams are unconstrained. Beam count, move, load and unload
capacities limit concurrency. Asynchronous motion, nonlinear acceleration,
partial pickup, crossover and arbitrary reconfiguration are excluded.

The QMAP JSON in literature is the upstream documentation example. Its
positions and operating assumptions belong to that compiler. Do not pass it
as an AtomRoute schema. See the [external notes](EXTERNAL.md).

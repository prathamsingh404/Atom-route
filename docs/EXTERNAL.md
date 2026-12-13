# Interoperability

## MQT QMAP

Use the repository root with the external extra installed. The optional adapter
runs the installed module under Python isolated mode in a temporary directory.
It passes a bounded, explicit input over stdin with a 60 second default
timeout, captures stdout/stderr and never executes downloaded benchmark scripts.

```sh
atomroute qmap benchmarks/third_party/qmap/parallel.qasm --mode aware --out runs/aware
atomroute qmap benchmarks/third_party/qmap/parallel.qasm --mode agnostic --out runs/agnostic
```

QMAP 3.11.0 exposes RoutingAwareCompiler, RoutingAgnosticCompiler and
ZonedNeutralAtomArchitecture in mqt.qmap.na.zoned. Both compilers were run on
the [guide machine](../architectures/literature/qmap.json). See the
[upstream source and attribution](../benchmarks/third_party/qmap/README.md).
The guide uses global RY, local RZ and CZ. Restrict this adapter to a nonempty
CZ-only normalization. It does not attempt global rotation synthesis.

Each external JSON includes raw NAViz, version, native statistics, measured
compile-call seconds, architecture and circuit hashes and imported blocks.
For this paired-SLM example only, reconstruct endpoint coordinates, require
load before motion, store before CZ, distinct endpoints and a final static
state. During CZ identify illuminated pairs separated by 2 µm along x in
the guide rectangle. Compare the multiset to the native CZ input because
CZ gates commute. Path length sums consecutive Euclidean displacements.
Transfers count individual atoms. Native stats keep upstream units. A
NAViz stage is a zone instruction. Default animation time parameters differ
from the architecture example. The checks do not certify beam paths,
spectator physics, timing or real execution. PARTIAL exits 1 intentionally.

## Other artifacts reviewed

* [ZAC](https://github.com/UCLA-VAST/ZAC) uses zoned configurations and ZAIR.
  Explicit reuse is comparable conceptually. A reliable importer needs a
  version-specific mapping of the transport groups and intermediate positions.
* [Bloqade Lanes](https://github.com/QuEraComputing/bloqade-lanes/tree/e139c7a128b6440cc432c1add5ecf836c430a624)
  ArchSpec addresses words, zones, buses, modes and paths. Its Rust ISA
  validator separates structural, capability, address and optional stack
  checks. A lane edge here cannot supply that information. No Bloqade
  bytecode was generated or passed to its validator.
* [NAKO](https://arxiv.org/pdf/2610.39296) constructs resource witnesses under
  a staged model. A targeted public artifact search and full-paper search for
  a GitHub link did not establish a licensed dataset usable here. No NAKO
  results are reported. An importer should keep the witness, mapping and
  conditional resource tuple together.
* [QASMBench](https://github.com/pnnl/QASMBench),
  [MQT Bench](https://github.com/munich-quantum-toolkit/bench) and
  [SupermarQ](https://github.com/Infleqtion/client-superstaq/tree/main/supermarq-benchmarks)
  are possible sources of additional logical circuits. Only the three
  attributed upstream QMAP test cases were included for this evaluation.
  Users can pass compatible local QASM directly. No claim of benchmark-wide
  compatibility follows from format support.

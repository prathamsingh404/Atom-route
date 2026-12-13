# Scope of the evidence

AtomRoute is a CPU research tool for digital circuits on explicit synthetic
models. No quantum device was contacted. No vendor endorsement, hardware
certification, validated heating model, experimental fidelity prediction,
algorithmic priority, or superiority over another compiler is claimed.

* Static Qiskit circuits and the parser-supported OpenQASM subset only. No
  dynamic control, calibration, pulse operations, loss recovery or mid-circuit
  feed-forward. Full matrix checks stop at eight wires by default. Numerical
  agreement is subject to finite precision and the Qiskit implementation.
* Trap sites are points in two dimensions. Geometry covers affine segments
  and stationary holds. No accelerating or curved primitives, arbitrary region
  obstacles, dense optical fields, or general global illumination. The
  geometric fixture enumerates a finite complete straight-line graph.
* Beam checks apply only to occupied intersections in synchronous blocks.
  Fixed lanes implement declared resources and buffers without a trapping
  mechanism handoff. QMAP validation is partial and architecture-specific.
* Planner failures may be search failures. No complete multi-agent solver,
  continuous-time optimizer or joint parallel optimality guarantee. The serial
  solver is exact within its documented restrictions. Enumeration uses
  independent successor generation and the common validator.
* Planning and search time budgets are cooperative. A single graph operation,
  model construction step or validation can overrun a deadline. The standalone
  compiler is not a sandbox for maliciously large inputs. The QMAP subprocess
  has a separate wall timeout.
* Benchmarks are small designed cases. Full validation, normalized input and
  evidence matter more than runtime rankings. Some failure modes are studied
  through tests rather than statistical sweeps. No formal confidence or
  general performance claim is warranted.
* Future work includes wider beam concurrency, joint scheduling, independent
  QCEC, permissions and converters for additional upstream artifacts, peak
  memory profiling, calibrated inputs and a separately blinded evaluation.

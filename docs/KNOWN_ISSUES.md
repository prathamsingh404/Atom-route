# Known issues and failure evidence

* Long diagonal routes can pass near occupied interaction or storage sites. On the original
  layout the return from i000 to s050 failed on repeated pairs, and star CZ
  site selection failed at gates 244 and 352. A different buffer layout is
  available for comparison. It cannot certify the original schedule.
* Increasing minimum beam spacing above 4000 nm rejects a simultaneous
  proposal. The heuristic does not backtrack through all previous assignments.
  Try disabling parallelism on the same machine when comparing proposals.
* The 4-wire chain reached UNKNOWN on a five-second budget. A 60-second
  follow-up solved it. Running on slower CPUs may produce different statuses.
* A simple split of the crossing Bell fixture leaves incorrect downstream
  sources. The controller finds a different repair. Missing CZ and reversed
  ordered operands remain unresolved. The repair controller does not synthesize
  gates or search arbitrary edit sequences.
* Reports draw the entire machine. Dense arrays can have overlapping labels.
  The active instruction list and event records are authoritative. All
  displayed zone strips and site spacing are schematic.
* Run directories must be new. A second execution with the same path exits
  with a file-exists error to preserve evidence. Git metadata can be absent
  outside a checkout. Reordered or replaced dependencies can change native IR.
* Failure rows may only contain an error and elapsed wall time. A plan that
  raises before returning has no exported physical schedule. The development
  and evaluation results predate the static conflict cache. See the separate
  follow-up and cached panels.

# Reproduction and provenance

Use the [installation guide](INSTALLATION.md) first. All paths below are
relative to the checkout root. Use a **new directory** for each write.
The default output lives below runs/ with a UTC timestamp.

## Audit existing evidence

```sh
atomroute evidence verify results/bell
atomroute reproduce results/bell
atomroute reproduce results/exact --mode replay
atomroute reproduce results/repaired --mode metrics
atomroute reproduce results/bell --mode recompile --out runs/fresh
python scripts/analyze.py
```

Verification checks the complete file inventory under the run, excluding the
manifest itself. Replay checks the original source, IR and architecture
bindings, rebuilds execution and compares event snapshots. Metrics mode
recalculates the same cost parameters. The default combines both. Revalidate
mode skips saved event and metric comparison. Recompile performs a new search
for compiler-generated schedules, never an implicit repair. Solver runtime
and selection can differ. Reproduce a repair with the original schedule and
the repair command. Inspect invalid runs via their JSON report.

The analyzer checks the panel manifests and hashes, reloads normalized circuits,
architectures and schedules, verifies repaired and regenerated outputs,
recomputes every reported internal metric and reinspects external NAViz blocks.
It regenerates statistics.json and families.png. It does not rerun QMAP or
claim the failed searches are impossible. Generated QASM is for inspection.
The canonical IR object is the replay source for generated families. To
repeat original lowering use the workload generator and its seed.

## Fresh panels

```sh
atomroute benchmark --suite development --out runs/dev
atomroute benchmark --suite evaluation --external --out runs/eval
atomroute benchmark --suite followup --out runs/extended
atomroute benchmark --suite cached --out runs/cache
```

A mixed panel writes its data and exits 1. A run without the external flag
skips the six QMAP attempts. Each result row has a study and status. Find a
referenced object by appending .json.gz to its SHA-256 under objects/. Inputs
use .qasm. External traces are readable JSON alongside rows.json. Extract any
valid example with the standard library.

```python
import gzip, json
from pathlib import Path
from atomroute.hardware import Hardware
from atomroute.frontend import Circuit
from atomroute.physical import Schedule
from atomroute.validation import validate

root = Path("results/evaluation")
row = json.loads((root / "rows.json").read_bytes())[0]
def read(cls, key):
    path = root / "objects" / (row[key] + ".json.gz")
    return cls.model_validate_json(gzip.decompress(path.read_bytes()))

h, c, s = read(Hardware, "architecture"), read(Circuit, "circuit"), read(Schedule, "schedule")
print(validate(h, c, s))
```

## Version boundaries

|Data|Source revision|Observation|
|---|---|---|
|development and evaluation|d22c1a7|Frozen panel before obstacle cache|
|followup|b706688|Original buffered code loaded at launch. Manifest records a tracked edit at completion while work continued on the cache.|
|cached|c580b5d|Clean run after cache change|
|Bell and exact bundles|3187979|Built wheel installed into a separate Python environment|

For historical planner timing behavior use a separate clone checked out at
the corresponding commit. The initial benchmark entry point at those
revisions was the Python API, before CLI packaging was complete.

```python
from pathlib import Path
from atomroute.benchmark import benchmark
benchmark(Path("runs/repeat"), "evaluation", include_external=True)
```

Current code includes the cache for all commands. Neither the followup
command nor a larger timeout disables it. Solver timeouts and system load
are variable. Git revision is taken from the current working directory.
A hash inventory supports integrity checks against trusted records only.

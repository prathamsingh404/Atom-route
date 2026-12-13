# Contributing

Read [AGENTS.md](AGENTS.md), [scope](docs/LIMITATIONS.md) and the latest
[review](docs/DEVELOPMENT_LOG.md). Install the locked developer dependencies
and use a new run directory for each experiment.

```sh
uv sync --locked --python 3.11 --all-extras
uv run --no-sync ruff format --check src tests scripts
uv run --no-sync ruff check src tests scripts
uv run --no-sync pytest -q
uv run --no-sync python scripts/analyze.py
```

For a new primitive, define its units, continuous semantics, control reservations
and failure diagnostic. Supply a hand-authored accepted trace and a nearby
rejected one before adding a generator. Update schemas with scripts/schemas.py.
Keep optimization independent of validation. Document any search bounds,
timeouts, negative results, hardware provenance and changed evaluation
partitions. Avoid committing environments, temporary runs, secrets or upstream
material without redistribution rights. Use focused commits and report exact
reproduction commands.

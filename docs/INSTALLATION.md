# Installation

Start in the cloned repository root. Python 3.11.16 on Windows is the
measured environment. The package declares 3.11 and 3.12. Use 3.11 for
reproduction. No GPU, server, cloud credentials or device account is needed.

## Locked checkout

With uv installed, use an isolated local environment.

```sh
uv sync --locked --python 3.11 --all-extras
uv run --no-sync atomroute doctor
uv run --no-sync pytest -q
```

Use only `--extra dev` instead of `--all-extras` to omit QMAP.
For the core only, omit both. Plain commands assume environment activation.
On Windows PowerShell, run `.\.venv\Scripts\Activate.ps1` or use
`.\.venv\Scripts\atomroute.exe` directly. On Linux or macOS use
`source .venv/bin/activate`. The lock includes platform markers. Other
platforms may require compatible native wheels.

## Pip or wheel

```sh
python -m venv .venv
# Activate it first
python -m pip install -e ".[dev,external]"
atomroute doctor
```

For a distributable wheel, run `uv build --wheel` and install
`dist/atomroute-0.1.0-py3-none-any.whl` in another environment. Verify with
`python -I -c "import atomroute; print(atomroute.__file__)"`. Circuit inputs,
synthetic models, QMAP example, benchmarks and reports are repository assets.
Run the README examples from the repository root. A wheel installation alone
can accept external input and architecture paths.

## Troubleshooting

A missing QASM 3 importer indicates an incomplete installation. Check the
doctor output and reinstall the locked dependencies. If a native wheel is
unavailable, try the documented CPython version and a fresh environment.
The external test skips when QMAP is absent. A hardlink warning from uv on
different drives means files are copied. The local install succeeded this way.
No dependency must be installed system-wide.

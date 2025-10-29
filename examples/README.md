# HawkEars Examples

This directory collects ready-to-run demonstrations for both the CLI and Python API.

- `run_quick_analysis.sh` — invoke the CLI on the bundled `recordings/` sample.
- `show_configs.sh` — inspect available configuration presets.
- `api_batch_inference.py` — run inference directly from Python and inspect the resulting CSV with pandas.
- `api_config_overview.py` — dump configuration parameters from code.
- `notebooks/hawkears_parameter_tuning.ipynb` — exploratory workflow that re-runs inference, inspects label tables, and plots simple summaries.

### How to reproduce the quick tests

Activate the project virtual environment (`source .venv/bin/activate`) before running any commands.

```bash
# CLI smoke test
source .venv/bin/activate && bash examples/run_quick_analysis.sh examples/out_cli

# Programmatic inference (prints a preview of the CSV)
source .venv/bin/activate && python examples/api_batch_inference.py

# Inspect configuration presets (tabular CLI output)
source .venv/bin/activate && bash examples/show_configs.sh

# Dump configuration presets in plain text from Python
source .venv/bin/activate && python examples/api_config_overview.py
```

The notebook can be launched from the repo root with `jupyter lab` (after installing `jupyterlab ipywidgets`).

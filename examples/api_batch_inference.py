"""Minimal Python example that runs HawkEars analysis from code."""
from __future__ import annotations

from pathlib import Path

import pandas as pd

from hawkears.analyze import build_arg_parser, run_analysis


def run_sample(input_path: Path, output_path: Path) -> None:
    output_path.mkdir(parents=True, exist_ok=True)

    parser = build_arg_parser()
    args = parser.parse_args([])  # populate defaults
    args.input = str(input_path)
    args.output = str(output_path)
    args.threads = 1
    args.rtype = "both"
    args.band = 0  # prefer common names for notebook-style exploration

    analyzers = run_analysis(args)
    total_labels = sum(len(analyzer.labels) for analyzer in analyzers)
    print(f"Generated {total_labels} labels across {len(analyzers)} recording(s)")

    labels_csv = output_path / "HawkEars_labels.csv"
    if labels_csv.exists():
        df = pd.read_csv(labels_csv)
        print(f"\nTop label rows from {labels_csv}:")
        print(df.head())
    else:
        print("No standard label CSV emitted (check --rtype setting).")


if __name__ == "__main__":
    run_sample(Path("recordings"), Path("recordings/out_api"))

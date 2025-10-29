from __future__ import annotations

import argparse
from dataclasses import asdict, is_dataclass
from pathlib import Path
from typing import Optional

import typer
from rich.console import Console
from rich.table import Table

from .. import __version__
from ..core import cfg, configs

app = typer.Typer(add_completion=False, no_args_is_help=True)
config_app = typer.Typer(help="Inspect and compare packaged HawkEars configuration presets.")
app.add_typer(config_app, name="config")

console = Console()


def _parse_defaults(parser: argparse.ArgumentParser) -> argparse.Namespace:
    """Return a namespace populated with the parser defaults."""
    return parser.parse_args([])


def _handle_failure(exc: Exception) -> None:
    console.print(f"[red]Error:[/red] {exc}")
    raise typer.Exit(code=1)


def _analysis_module():
    from .. import analyze as analyze_module

    return analyze_module


def _training_module():
    from .. import train as train_module

    return train_module


def _perch_module():
    from .. import perch as perch_module

    return perch_module


def _section_dict(section) -> dict:
    """Return a best-effort mapping of configuration attributes."""
    if is_dataclass(section):
        dataclass_fields = getattr(section, "__dataclass_fields__", {})
        if dataclass_fields:
            return {name: getattr(section, name) for name in dataclass_fields.keys()}
        try:
            values = asdict(section)
            if values:
                return values
        except TypeError:
            pass

    values = {}
    for attr in dir(section):
        if attr.startswith("_"):
            continue
        value = getattr(section, attr)
        if callable(value):
            continue
        values[attr] = value
    return values

@app.command()
def version() -> None:
    """Print the installed HawkEars version."""
    console.print(f"HawkEars {__version__}")


@app.command()
def analyze(
    input_path: Path = typer.Argument(..., help="Audio file or directory to analyze."),
    output: Optional[Path] = typer.Option(None, "--output", "-o", help="Directory to store results; defaults to the input location."),
    start: Optional[str] = typer.Option(None, "--start", "-s", help="Optional start time (hh:mm:ss)."),
    end: Optional[str] = typer.Option(None, "--end", "-e", help="Optional end time (hh:mm:ss)."),
    min_score: float = typer.Option(cfg.infer.min_score, "--min-score", help="Minimum confidence threshold for labels."),
    overlap: float = typer.Option(cfg.infer.spec_overlap_seconds, "--overlap", help="Spectrogram overlap in seconds."),
    merge: bool = typer.Option(True, "--merge/--no-merge", help="Merge adjacent labels for the same species."),
    banding_codes: bool = typer.Option(bool(cfg.infer.use_banding_codes), "--banding/--common-names", help="Emit 4-letter banding codes instead of common names."),
    recurse: bool = typer.Option(False, "--recurse/--no-recurse", help="Recursively process subdirectories."),
    threads: int = typer.Option(cfg.infer.num_threads, "--threads", help="Number of worker threads."),
    debug: bool = typer.Option(False, "--debug", help="Debug mode (analyze a single spectrogram with verbose output)."),
    embed: bool = typer.Option(False, "--embed", help="Generate embeddings pickle for each recording."),
    fast: bool = typer.Option(False, "--fast", help="Use the fast ensemble variant."),
    output_type: str = typer.Option("audacity", "--rtype", help="Output format: audacity | csv | both."),
    power: float = typer.Option(cfg.infer.audio_exponent, "--power", help="Exponent applied to mel spectrograms."),
    date: Optional[str] = typer.Option(None, "--date", help="Recording date (yyyymmdd, mmdd, or 'file' to derive from filename)."),
    lat: Optional[float] = typer.Option(None, "--lat", help="Latitude for occurrence filtering."),
    lon: Optional[float] = typer.Option(None, "--lon", help="Longitude for occurrence filtering."),
    region: Optional[str] = typer.Option(None, "--region", help="eBird region code (alternative to lat/lon)."),
    filelist: Optional[Path] = typer.Option(None, "--filelist", help="CSV providing per-file metadata overrides."),
    unfiltered: bool = typer.Option(bool(cfg.infer.do_unfiltered), "--unfiltered/--filtered-only", help="Keep unfiltered predictions when filters are active."),
    lpf: bool = typer.Option(bool(cfg.infer.do_lpf), "--lpf/--no-lpf", help="Enable low-pass filtering."),
    lpf_start: int = typer.Option(cfg.infer.lpf_start_freq, "--lpf-start", help="Low-pass filter start frequency (Hz)."),
    lpf_end: int = typer.Option(cfg.infer.lpf_end_freq, "--lpf-end", help="Low-pass filter end frequency (Hz)."),
    lpf_damp: float = typer.Option(cfg.infer.lpf_damp, "--lpf-damp", help="Low-pass filter damping factor (0-1)."),
    hpf: bool = typer.Option(bool(cfg.infer.do_hpf), "--hpf/--no-hpf", help="Enable high-pass filtering."),
    hpf_start: int = typer.Option(cfg.infer.hpf_start_freq, "--hpf-start", help="High-pass filter start frequency (Hz)."),
    hpf_end: int = typer.Option(cfg.infer.hpf_end_freq, "--hpf-end", help="High-pass filter end frequency (Hz)."),
    hpf_damp: float = typer.Option(cfg.infer.hpf_damp, "--hpf-damp", help="High-pass filter damping factor (0-1)."),
    bpf: bool = typer.Option(bool(cfg.infer.do_bpf), "--bpf/--no-bpf", help="Enable band-pass filtering."),
    bpf_start: int = typer.Option(cfg.infer.bpf_start_freq, "--bpf-start", help="Band-pass filter lower bound (Hz)."),
    bpf_end: int = typer.Option(cfg.infer.bpf_end_freq, "--bpf-end", help="Band-pass filter upper bound (Hz)."),
    bpf_damp: float = typer.Option(cfg.infer.bpf_damp, "--bpf-damp", help="Band-pass filter damping factor (0-1)."),
) -> None:
    """Run HawkEars analysis over files or directories."""
    analyze_mod = _analysis_module()
    parser = analyze_mod.build_arg_parser()
    args = _parse_defaults(parser)
    args.input = str(input_path)
    args.output = str(output or "")
    args.start = start or ""
    args.end = end or ""
    args.min_score = min_score
    args.overlap = overlap
    args.merge = 1 if merge else 0
    args.band = int(banding_codes)
    args.recurse = recurse
    args.threads = threads
    args.debug = debug
    args.embed = embed
    args.fast = fast
    args.rtype = output_type
    args.power = power
    args.date = date
    args.lat = lat
    args.lon = lon
    args.region = region
    args.filelist = str(filelist) if filelist else None
    args.unfilt = 1 if unfiltered else 0
    args.lpf = 1 if lpf else 0
    args.lpfstart = lpf_start
    args.lpfend = lpf_end
    args.lpfdamp = lpf_damp
    args.hpf = 1 if hpf else 0
    args.hpfstart = hpf_start
    args.hpfend = hpf_end
    args.hpfdamp = hpf_damp
    args.bpf = 1 if bpf else 0
    args.bpfstart = bpf_start
    args.bpfend = bpf_end
    args.bpfdamp = bpf_damp

    output_dir = output if output is not None else (input_path if input_path.is_dir() else input_path.parent)

    try:
        analyzers = analyze_mod.run_analysis(args)
    except Exception as exc:  # pragma: no cover - runtime errors reported nicely
        _handle_failure(exc)
        return

    total_labels = sum(len(analyzer.labels) for analyzer in analyzers)
    console.print(f"[green]Analysis complete.[/green] Generated {total_labels} labels → {output_dir}")


@app.command()
def train(
    config: str = typer.Option("base", "--config", "-c", help="Configuration preset to use."),
    epochs: Optional[int] = typer.Option(None, "--epochs", "-e", help="Override number of epochs."),
    debug: bool = typer.Option(False, "--debug", help="Enable debug logging."),
) -> None:
    """Train HawkEars models using the packaged Lightning workflow."""
    train_mod = _training_module()
    parser = train_mod.build_train_parser()
    args = _parse_defaults(parser)
    args.config = config.lower()
    args.epochs = epochs
    args.debug = debug

    try:
        train_mod.run_training(args)
    except Exception as exc:  # pragma: no cover
        _handle_failure(exc)
        return

    console.print(f"[green]Training finished.[/green] config={args.config}")


@app.command()
def perch(
    input_path: Path = typer.Argument(..., help="Audio file or directory to analyze with Google Perch."),
    output: Optional[Path] = typer.Option(None, "--output", "-o", help="Directory to store Perch label files."),
    min_score: float = typer.Option(cfg.infer.min_score, "--min-score", help="Minimum confidence for Perch labels."),
) -> None:
    """Run the external Google Perch classifier and emit HawkEars-compatible labels."""
    perch_mod = _perch_module()
    parser = perch_mod.build_perch_parser()
    args = _parse_defaults(parser)
    args.input = str(input_path)
    args.output = str(output or "")
    args.min_score = min_score

    output_dir = output if output is not None else (input_path if input_path.is_dir() else input_path.parent)

    try:
        perch_mod.run_perch(args)
    except Exception as exc:  # pragma: no cover
        _handle_failure(exc)
        return

    console.print(f"[green]Perch analysis complete.[/green] Labels saved to {output_dir}")


@config_app.command("list")
def list_configs() -> None:
    """List available configuration presets."""
    table = Table(title="Available configs")
    table.add_column("Name", justify="left")
    for name in sorted(configs.keys()):
        table.add_row(name)
    table.add_row("current")
    console.print(table)


@config_app.command("show")
def show_config(name: str = typer.Argument("current", help="Config name or 'current' to show the active configuration.")) -> None:
    """Display the parameters for a configuration preset."""
    if name == "current":
        config_obj = cfg
    else:
        key = name.lower()
        if key not in configs:
            _handle_failure(ValueError(f"Configuration '{name}' not found."))
            return
        config_obj = configs[key]()

    table = Table(title=f"Configuration: {name}")
    table.add_column("Section", style="cyan")
    table.add_column("Field")
    table.add_column("Value")

    for section_name in ("audio", "train", "infer", "misc"):
        section = getattr(config_obj, section_name)
        values = _section_dict(section)
        for field, value in values.items():
            table.add_row(section_name, field, str(value))
    console.print(table)


if __name__ == "__main__":
    app()

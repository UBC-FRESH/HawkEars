"""Top-level package for HawkEars.

This module exposes the key public APIs so users can import ``hawkears`` and
access the analysis and training helpers without needing to know the internal
layout.  The package version is sourced from ``VERSION`` which is installed as
package data.
"""

from __future__ import annotations

from importlib import resources

from .analyze import Initializer, Analyzer, analyze_cli  # noqa: F401
from .core import cfg, configs, set_config  # noqa: F401
from .perch import Analyzer as PerchAnalyzer, perch_cli  # noqa: F401
from .train import Trainer, train_cli  # noqa: F401

__all__ = [
    "Analyzer",
    "Initializer",
    "Trainer",
    "PerchAnalyzer",
    "analyze_cli",
    "train_cli",
    "perch_cli",
    "cfg",
    "configs",
    "set_config",
    "__version__",
]


def _load_version() -> str:
    version_file = resources.files(__package__).joinpath("VERSION")
    try:
        with version_file.open("r", encoding="utf-8") as handle:
            return handle.read().strip()
    except FileNotFoundError:
        return "0.0.0"


__version__ = _load_version()

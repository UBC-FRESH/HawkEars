"""Inspect the HawkEars configuration presets from Python."""
from __future__ import annotations

from dataclasses import asdict, is_dataclass

from hawkears.core.configs import cfg, configs, set_config


def _section_dict(section) -> dict:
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


def dump_config(name: str) -> None:
    set_config(name)
    print(f"\n[{name}] configuration")
    for section_name in ("audio", "train", "infer", "misc"):
        section = getattr(cfg, section_name)
        print(f"  {section_name}:")
        values = _section_dict(section)
        for key, value in values.items():
            print(f"    {key} = {value}")


def main() -> None:
    print("Available presets:")
    for key in sorted(configs):
        print(f" - {key}")

    dump_config("base")


if __name__ == "__main__":
    main()

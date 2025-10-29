#!/usr/bin/env bash
# Convenience wrapper to inspect available HawkEars configuration presets.
set -euo pipefail

hawkears config list

printf '\n---\n' >&2

hawkears config show base

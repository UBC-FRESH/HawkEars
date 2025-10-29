#!/usr/bin/env bash
# Quick smoke test for the HawkEars CLI against the bundled sample recording.
# Usage: bash run_quick_analysis.sh [output_dir]

set -euo pipefail

OUTPUT_DIR=${1:-"recordings/out"}

mkdir -p "${OUTPUT_DIR}"

hawkears analyze recordings \
  --output "${OUTPUT_DIR}" \
  --threads 1 \
  --rtype both \
  --common-names

printf '\nSaved outputs to %s\n' "${OUTPUT_DIR}" >&2

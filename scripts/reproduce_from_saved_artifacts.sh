#!/usr/bin/env bash
set -euo pipefail
python scripts/10_make_tables.py
python scripts/11_make_figures.py
python scripts/12_validate_claims.py

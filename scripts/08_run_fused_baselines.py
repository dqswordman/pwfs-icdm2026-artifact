#!/usr/bin/env python3
from __future__ import annotations

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

print("run_fused_baselines: full rerun hook. The saved-artifact path is validated by scripts/12_validate_claims.py.")

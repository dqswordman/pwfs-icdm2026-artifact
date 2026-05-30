#!/usr/bin/env python3
from __future__ import annotations

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from pwfs.tables import make_table_v, make_table_vi

(ROOT / "artifacts/tables").mkdir(parents=True, exist_ok=True)
make_table_v(ROOT).to_csv(ROOT / "artifacts/tables/table_V_main_results.csv", index=False)
make_table_vi(ROOT).to_csv(ROOT / "artifacts/tables/table_VI_frequency_quota.csv", index=False)
print("Regenerated Tables V and VI from saved artifacts.")

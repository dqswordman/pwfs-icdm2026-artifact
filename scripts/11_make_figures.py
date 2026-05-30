#!/usr/bin/env python3
from __future__ import annotations

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from pwfs.figures import quota_figure, threshold_figure, case_trace_figure

(ROOT / "artifacts/figures").mkdir(parents=True, exist_ok=True)
quota_figure(ROOT)
threshold_figure(ROOT)
case_trace_figure(ROOT)
print("Regenerated or verified Figures 3-5.")

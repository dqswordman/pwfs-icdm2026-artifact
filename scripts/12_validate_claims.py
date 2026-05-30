#!/usr/bin/env python3
from __future__ import annotations

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from pwfs.audit import validate_all

errors = validate_all(ROOT)
if errors:
    print("CLAIM_AUDIT_FAILED")
    for err in errors:
        print(f"- {err}")
    raise SystemExit(2)
print("Claim validation PASS")

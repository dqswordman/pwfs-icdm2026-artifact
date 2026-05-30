#!/usr/bin/env python3
from __future__ import annotations

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

import urllib.request

DATA = ROOT / "data" / "downloads"
DATA.mkdir(parents=True, exist_ok=True)

SOURCES = {
    "adult.data": "https://archive.ics.uci.edu/ml/machine-learning-databases/adult/adult.data",
    "adult.test": "https://archive.ics.uci.edu/ml/machine-learning-databases/adult/adult.test",
}

for name, url in SOURCES.items():
    target = DATA / name
    if not target.exists():
        urllib.request.urlretrieve(url, target)
print("Downloaded available public source files. Diabetes download may require accepting UCI repository access terms through the official page.")

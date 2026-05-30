from __future__ import annotations

import json
from pathlib import Path

import pandas as pd


RUNS = {
    "adult_mi_x_seed": "Adult MIxSeed",
    "adult_imputation_only": "Adult imputation-only",
    "adult_m5_seed3_fixed_pool": "Adult m=5xseed",
    "diabetes_mi_x_seed_mlp": "Diabetes MLP",
    "diabetes_mi_x_seed_logistic": "Diabetes logistic",
}


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def make_table_v(root: Path) -> pd.DataFrame:
    rows = []
    for run, label in RUNS.items():
        summary = load_json(root / "artifacts/runs" / run / "run_manifest.json")
        rows.append({
            "run": label,
            "worlds": summary["n_worlds"],
            "candidates": summary["n_candidates"],
            "pwfs_accept": summary["n_pwfs_accept"],
            "flips_vs_single_world": summary["flip_vs_single_world"],
            "flips_vs_world_frequency": summary["flip_vs_world_frequency"],
        })
    return pd.DataFrame(rows)


def make_table_vi(root: Path) -> pd.DataFrame:
    selected = [
        ("adult_mi_x_seed", "5of9"),
        ("adult_mi_x_seed", "9of9"),
        ("adult_m5_seed3_fixed_pool", "8of15"),
        ("adult_m5_seed3_fixed_pool", "15of15"),
        ("diabetes_mi_x_seed_mlp", "5of9"),
        ("diabetes_mi_x_seed_mlp", "9of9"),
    ]
    rows = []
    for run, quota_label in selected:
        df = pd.read_csv(root / "artifacts/runs" / run / "frequency_quota_sweep.csv")
        row = df[df["quota_label"] == quota_label].iloc[0]
        rows.append({
            "run": RUNS[run].replace("MIxSeed", "9-world").replace("m=5xseed", "15-world"),
            "quota": quota_label.replace("of", "/"),
            "accepted": int(row["n_accept"]),
            "extra_vs_pwfs": int(row["neighbor_accept_pwfs_reject"]),
        })
    return pd.DataFrame(rows)


def copy_table(path: Path) -> pd.DataFrame:
    return pd.read_csv(path)

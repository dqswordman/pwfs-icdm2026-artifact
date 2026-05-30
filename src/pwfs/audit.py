from __future__ import annotations

import json
from pathlib import Path

import pandas as pd


EXPECTED = {
    "adult_mi_x_seed": (1466, 486, 40, 37),
    "adult_imputation_only": (1466, 518, 8, 11),
    "adult_m5_seed3_fixed_pool": (1466, 478, 45, 40),
    "diabetes_mi_x_seed_mlp": (2727, 45, 12, 11),
    "diabetes_mi_x_seed_logistic": (2727, 51, 9, 9),
}


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def validate_main_results(root: Path) -> list[str]:
    errors = []
    for run, (n_candidates, n_pwfs, flips_sw, flips_wf) in EXPECTED.items():
        df = pd.read_csv(root / "artifacts/runs" / run / "operator_decisions.csv")
        got = (
            len(df),
            int(df["pwfs_accept"].sum()),
            int((df["pwfs_accept"] != df["single_world_accept"]).sum()),
            int((df["pwfs_accept"] != df["world_frequency_accept"]).sum()),
        )
        exp = (n_candidates, n_pwfs, flips_sw, flips_wf)
        if got != exp:
            errors.append(f"{run}: expected {exp}, got {got}")
    return errors


def validate_quota(root: Path) -> list[str]:
    errors = []
    for run in ["adult_mi_x_seed", "adult_m5_seed3_fixed_pool", "diabetes_mi_x_seed_mlp"]:
        df = pd.read_csv(root / "artifacts/runs" / run / "frequency_quota_sweep.csv")
        unanimous = df[df["quota"] == df["n_worlds"]]
        if unanimous.empty:
            errors.append(f"{run}: missing unanimous quota row")
        elif int(unanimous.iloc[0]["neighbor_accept_pwfs_reject"]) != 0:
            errors.append(f"{run}: unanimous quota has nonzero extra candidates")
    return errors


def validate_files(root: Path) -> list[str]:
    required = [
        "artifacts/tables/table_V_main_results.csv",
        "artifacts/tables/table_VI_frequency_quota.csv",
        "artifacts/tables/table_VII_fused_baselines.csv",
        "artifacts/tables/table_VIII_bootstrap_ci.csv",
        "artifacts/tables/table_IX_sensitivity.csv",
        "artifacts/tables/table_X_case_studies.csv",
        "artifacts/figures/figure_3_frequency_quota.png",
        "artifacts/figures/figure_4_threshold_sensitivity.png",
        "artifacts/figures/figure_5_case_traces.png",
    ]
    return [p for p in required if not (root / p).exists()]


def validate_all(root: Path) -> list[str]:
    return validate_main_results(root) + validate_quota(root) + validate_files(root)

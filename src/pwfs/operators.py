from __future__ import annotations

import pandas as pd


def pwfs_accept(world_metrics: pd.DataFrame, eta: float = 0.004, delta: float = 0.03) -> pd.DataFrame:
    grouped = world_metrics.groupby("candidate_id").agg(
        min_fail_support=("fail_support", "min"),
        min_lift=("lift", "min"),
        mean_fail_support=("fail_support", "mean"),
        mean_lift=("lift", "mean"),
    )
    grouped["pwfs_accept"] = (grouped["min_fail_support"] >= eta) & (grouped["min_lift"] >= delta)
    grouped["pwfs_score"] = grouped[["min_fail_support", "min_lift"]].assign(
        min_fail_support=lambda d: d["min_fail_support"] / eta,
        min_lift=lambda d: d["min_lift"] / delta,
    ).min(axis=1)
    return grouped.reset_index()


def frequency_accept(world_metrics: pd.DataFrame, quota: int, eta: float = 0.004, delta: float = 0.03) -> pd.DataFrame:
    passed = world_metrics.assign(
        passed=(world_metrics["fail_support"] >= eta) & (world_metrics["lift"] >= delta)
    )
    out = passed.groupby("candidate_id").agg(pass_worlds=("passed", "sum"), n_worlds=("world_id", "nunique"))
    out["frequency_accept"] = out["pass_worlds"] >= quota
    return out.reset_index()

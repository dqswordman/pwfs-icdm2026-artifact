# Plausible-World Failure Support Anonymous Artifact

This repository supports the anonymous ICDM 2026 submission:

"Plausible-World Failure Support: Lower-Envelope Subgroup Decisions under
Missingness and Model Multiplicity."

## Contents

This artifact contains:

- Source code for PWFS scoring and neighbor operators.
- Scripts for downloading public UCI Adult and Diabetes datasets.
- Parser semantics for Adult and Diabetes.
- Candidate-pool construction rules.
- Run manifests and random seeds.
- World-quality tables.
- Per-candidate, per-world support and lift metrics.
- Operator decisions.
- Frequency-quota sweeps.
- Mean and Q10 fused baselines.
- Stratified row-bootstrap confidence intervals.
- Threshold and language sensitivity summaries.
- Human-readable case-study traces.
- Scripts to regenerate the paper tables and figures from saved artifacts.

## What is not included

This repository does not include:

- Author names or affiliations.
- Raw UCI datasets.
- Private data.
- Patient identifiers.
- Development history.
- Old paper drafts.
- Interaction logs.
- Personal paths or local machine metadata.

## Quick reproduction from saved artifacts

Run:

```bash
bash scripts/reproduce_from_saved_artifacts.sh
python scripts/12_validate_claims.py
```

Expected regenerated outputs:

```text
artifacts/tables/table_V_main_results.csv
artifacts/tables/table_VI_frequency_quota.csv
artifacts/tables/table_VII_fused_baselines.csv
artifacts/tables/table_VIII_bootstrap_ci.csv
artifacts/tables/table_IX_sensitivity.csv
artifacts/tables/table_X_case_studies.csv
artifacts/figures/figure_3_frequency_quota.png
artifacts/figures/figure_4_threshold_sensitivity.png
artifacts/figures/figure_5_case_traces.png
```

## Full reproduction from public data

Run:

```bash
python scripts/00_download_public_data.py
python scripts/01_prepare_adult.py
python scripts/02_prepare_diabetes.py
python scripts/03_build_candidate_pools.py
python scripts/04_run_worlds.py
python scripts/05_score_world_metrics.py
python scripts/06_run_operators.py
python scripts/07_run_frequency_quota.py
python scripts/08_run_fused_baselines.py
python scripts/09_run_bootstrap_ci.py
python scripts/10_make_tables.py
python scripts/11_make_figures.py
python scripts/12_validate_claims.py
```

The full reproduction path is slower because it refits imputation and
prediction worlds. The saved-artifact path validates the paper tables without
retraining.

## Primary thresholds

```text
eta = 0.004
delta = 0.03
```

## Bootstrap

```text
B = 500
resampling unit = held-out evaluation rows
worlds fixed = true
candidate pools fixed = true
```

## Important interpretation note

The bootstrap intervals quantify held-out-row resampling uncertainty with fixed
worlds and fixed candidate pools. They do not measure uncertainty over every
possible imputation model, every possible model family, or every possible
train/test split.

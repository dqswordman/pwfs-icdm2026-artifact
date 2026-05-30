# Claim-to-Artifact Map

## Abstract claim: PWFS changes subgroup decisions relative to single-world, majority-frequency, and fused baselines.

Evidence:
- artifacts/tables/table_V_main_results.csv
- artifacts/tables/table_VII_fused_baselines.csv
- artifacts/runs/adult_mi_x_seed/operator_decisions.csv
- artifacts/runs/diabetes_mi_x_seed_mlp/operator_decisions.csv

## Table V: Main fixed-pool subgroup decision results

Adult MIxSeed:
- Paper values: candidates=1466, PWFS accept=486, flips vs SW=40, flips vs WF=37
- Evidence:
  - artifacts/runs/adult_mi_x_seed/operator_decisions.csv
  - artifacts/tables/table_V_main_results.csv

Adult imputation-only:
- Paper values: candidates=1466, PWFS accept=518, flips vs SW=8, flips vs WF=11
- Evidence:
  - artifacts/runs/adult_imputation_only/operator_decisions.csv
  - artifacts/tables/table_V_main_results.csv

Adult m=5xseed sensitivity:
- Paper values: candidates=1466, PWFS accept=478, flips vs SW=45, flips vs WF=40
- Evidence:
  - artifacts/runs/adult_m5_seed3_fixed_pool/operator_decisions.csv
  - artifacts/audits/m5_fixed_pool_audit.md
  - artifacts/tables/table_V_main_results.csv

Diabetes MLP:
- Paper values: candidates=2727, PWFS accept=45, flips vs SW=12, flips vs WF=11
- Evidence:
  - artifacts/runs/diabetes_mi_x_seed_mlp/operator_decisions.csv
  - artifacts/tables/table_V_main_results.csv

Diabetes logistic:
- Paper values: candidates=2727, PWFS accept=51, flips vs SW=9, flips vs WF=9
- Evidence:
  - artifacts/runs/diabetes_mi_x_seed_logistic/operator_decisions.csv
  - artifacts/tables/table_V_main_results.csv

## Table VI: Frequency quota pressure

Evidence:
- artifacts/runs/*/frequency_quota_sweep.csv
- artifacts/tables/table_VI_frequency_quota.csv

Required check:
- Unanimous WF extra vs PWFS must be 0 for Adult 9-world, Adult 15-world, and Diabetes MLP.

## Table VII: Fused baselines

Evidence:
- artifacts/runs/*/fused_baselines.csv
- artifacts/tables/table_VII_fused_baselines.csv

## Table VIII: Bootstrap CI

Evidence:
- artifacts/runs/adult_mi_x_seed/bootstrap_ci.json
- artifacts/runs/diabetes_mi_x_seed_mlp/bootstrap_ci.json
- artifacts/tables/table_VIII_bootstrap_ci.csv

## Table IX: Sensitivity

Evidence:
- artifacts/runs/*/threshold_sensitivity.csv
- artifacts/runs/*/language_sensitivity.csv
- artifacts/tables/table_IX_sensitivity.csv

## Table X: Case studies

Evidence:
- artifacts/case_studies/*.md
- artifacts/tables/table_X_case_studies.csv

## Figure 3

Evidence:
- artifacts/runs/*/frequency_quota_sweep.csv
- scripts/11_make_figures.py

## Figure 4

Evidence:
- artifacts/runs/adult_mi_x_seed/threshold_sensitivity.csv
- scripts/11_make_figures.py

## Figure 5

Evidence:
- artifacts/case_studies/*.md
- artifacts/runs/*/row_traces.parquet
- scripts/11_make_figures.py

# PWFS Human-Readable Case Study

- Case type: support_collapse
- Candidate: `g02463`
- Subgroup definition: insulin=Down AND A1Cresult=>7
- Single-world accept: True
- World-frequency accept: False
- PWFS accept: False
- Minimum failure support: 0.003798
- Minimum lift: 0.038283
- Rejection reason: lower-envelope support falls below threshold.

## Per-World Trace

| world_id   |   support_n |   fail_n |   coverage |   fail_support |      lift |   subgroup_error |   global_error |
|:-----------|------------:|---------:|-----------:|---------------:|----------:|-----------------:|---------------:|
| 0:101      |         465 |       81 |  0.0232361 |     0.00404757 | 0.0561144 |         0.174194 |       0.118079 |
| 0:202      |         465 |       80 |  0.0232361 |     0.0039976  | 0.0540138 |         0.172043 |       0.118029 |
| 0:303      |         465 |       82 |  0.0232361 |     0.00409754 | 0.058165  |         0.176344 |       0.118179 |
| 1:101      |         499 |       79 |  0.024935  |     0.00394763 | 0.0401375 |         0.158317 |       0.118179 |
| 1:202      |         499 |       78 |  0.024935  |     0.00389766 | 0.0384334 |         0.156313 |       0.117879 |
| 1:303      |         499 |       78 |  0.024935  |     0.00389766 | 0.0382834 |         0.156313 |       0.118029 |
| 2:101      |         473 |       76 |  0.0236358 |     0.00379772 | 0.0425474 |         0.160677 |       0.118129 |
| 2:202      |         473 |       79 |  0.0236358 |     0.00394763 | 0.0490898 |         0.167019 |       0.117929 |
| 2:303      |         473 |       76 |  0.0236358 |     0.00379772 | 0.0423475 |         0.160677 |       0.118329 |

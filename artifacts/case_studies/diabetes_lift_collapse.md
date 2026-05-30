# PWFS Human-Readable Case Study

- Case type: lift_collapse
- Candidate: `g01683`
- Subgroup definition: payer_code_grouped=MC AND diag_2_group=genitourinary
- Single-world accept: True
- World-frequency accept: True
- PWFS accept: False
- Minimum failure support: 0.004947
- Minimum lift: 0.029732
- Rejection reason: lower-envelope lift falls below threshold.

## Per-World Trace

| world_id   |   support_n |   fail_n |   coverage |   fail_support |      lift |   subgroup_error |   global_error |
|:-----------|------------:|---------:|-----------:|---------------:|----------:|-----------------:|---------------:|
| 0:101      |         670 |      100 |  0.0334799 |     0.004997   | 0.0311746 |         0.149254 |       0.118079 |
| 0:202      |         670 |      100 |  0.0334799 |     0.004997   | 0.0312245 |         0.149254 |       0.118029 |
| 0:303      |         670 |      100 |  0.0334799 |     0.004997   | 0.0310746 |         0.149254 |       0.118179 |
| 1:101      |         670 |      100 |  0.0334799 |     0.004997   | 0.0310746 |         0.149254 |       0.118179 |
| 1:202      |         670 |      100 |  0.0334799 |     0.004997   | 0.0313745 |         0.149254 |       0.117879 |
| 1:303      |         670 |       99 |  0.0334799 |     0.00494703 | 0.029732  |         0.147761 |       0.118029 |
| 2:101      |         670 |      100 |  0.0334799 |     0.004997   | 0.0311246 |         0.149254 |       0.118129 |
| 2:202      |         670 |      100 |  0.0334799 |     0.004997   | 0.0313245 |         0.149254 |       0.117929 |
| 2:303      |         670 |      100 |  0.0334799 |     0.004997   | 0.0309247 |         0.149254 |       0.118329 |

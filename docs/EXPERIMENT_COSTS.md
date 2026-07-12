# Model-call and runtime accounting

Calls are frozen manifest counts. Runtime and token columns are sums or means
over call-level `usage` records actually present in each `summary.json`; a dash
means that the summary did not preserve the field. These are generation costs,
not total evaluation costs. Separate evaluator wall time was not recorded
consistently and cannot be reconstructed without rerunning code.

| Experiment | Planned model calls | Timed usage records | Recorded generation wall time | Mean wall/call | Mean prompt tokens | Mean output tokens |
|---|---:|---:|---:|---:|---:|---:|
| Exact prompt repeat A/B | 32 | 0 | — | — | — | — |
| Contrastive abstraction | 50 | 34 | 464.84 s | 13.67 s | 1,192.9 | 892.7 |
| Spec revision v2 | 33 | 24 | 301.69 s | 12.57 s | 1,422.6 | 839.6 |
| Active diagnostics | 46 | 30 | 380.24 s | 12.67 s | 1,423.4 | 842.9 |
| Minimal representation choice | 9 | 9 | 45.59 s | 5.07 s | 1,589.7 | 227.4 |
| Feedback ownership to policy | 9 | 9 | 99.57 s | 11.06 s | 1,120.4 | 687.7 |
| Invariant preservation gate | 3 | 3 | 19.43 s | 6.48 s | 895.7 | 330.7 |
| Inverse lookup factorial | 12 | 12 | 62.73 s | 5.23 s | 899.0 | 296.4 |
| Corrected modular composition B | 18 | 6 | 75.36 s | 12.56 s | 1,010.0 | 828.5 |
| Concrete control repair | 6 | 6 | 37.77 s | 6.29 s | 476.0 | 388.8 |
| Action-universe factorial | 12 | 12 | 88.94 s | 7.41 s | 648.1 | 385.6 |
| Runtime action-universe replication | 20 | 20 | 128.13 s | 6.41 s | 658.8 | 404.1 |
| Source-form factorial | 40 | 40 | 253.37 s | 6.33 s | 630.0 | 401.8 |
| Matched-comment factorial | 30 | 30 | 186.52 s | 6.22 s | 651.0 | 392.8 |
| Natural repair lineages | 60 | 60 | 382.83 s | 6.38 s | 600.4 | 405.9 |

For scale, the 40-call source-form generation phase took about 4.22 minutes and
the 30-call matched-comment phase about 3.11 minutes in recorded model-call wall
time. The table does not add evaluation subprocess time, prompt construction,
file I/O, or human waiting time.

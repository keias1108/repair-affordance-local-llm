# Generated key results

This file is generated from frozen JSON by `scripts/build_public_tables.py`.
Scores are shown only with their local comparison context.

| Result | Frozen value | Source |
|---|---:|---|
| Exact 2,048 positive mapping policies | 3/16 | exact-prompt A/B |
| Zero-history positive mapping policies | 0/16 | exact-prompt A/B |
| True-contrast fresh-positive blind implementations | 3/8 | contrastive abstraction |
| Matched-evidence context selections | 3/3 | minimal representation choice |
| Forward-table inverse joint accuracy | 1.000 | inverse lookup factorial |
| Reverse-table inverse joint accuracy | 0.333 | inverse lookup factorial |
| Protected modular fresh wins | 6/6 | corrected modular B |
| Protected modular mean score | 55.0783 | suite local to corrected modular B |
| Strict runtime-action replication acquisition | 0/20 | preregistered result |
| `next`-normalized acquisition | 4/20 | post-hoc audit |
| Rich-comment source-form acquisition | 10/20 | parents matched on 1,672 enumerated cases |
| Neutral-comment source-form acquisition | 0/20 | parents matched on 1,672 enumerated cases |
| Aligned matched-comment acquisition | 7/10 | content x location factorial |
| Neutral matched-comment acquisition | 0/10 | content x location factorial |
| Misleading matched-comment acquisition | 0/10 | content x location factorial |
| Natural unedited v3 acquisition | 1/40 | natural repair lineages |

## Paired comment comparisons

Cells are `(left only, right only, both success, both failure)`. The exact McNemar test conditions on discordant pairs; the interval is the exact 95% Clopper-Pearson interval for the left-favoring direction among discordant pairs. Generation seeds are paired, so calls are not treated as independent Bernoulli samples. Five seeds are reused across source forms/locations; these descriptive tests do not model residual within-seed clustering.

| Comparison | Paired cells | Exact McNemar p | Discordant-direction 95% CI |
|---|---|---:|---:|
| Rich vs neutral | (10, 0, 0, 10) | 0.001953 | [0.692, 1.000] |
| Aligned vs neutral | (7, 0, 0, 3) | 0.015625 | [0.590, 1.000] |
| Aligned vs misleading | (7, 0, 0, 3) | 0.015625 | [0.590, 1.000] |

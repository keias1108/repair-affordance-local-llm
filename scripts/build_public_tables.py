#!/usr/bin/env python3
"""Regenerate and verify the compact public key-results table from frozen JSON."""

from __future__ import annotations

import argparse
from collections import Counter
import json
import math
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[1]


def load(relative: str):
    path = ROOT / relative
    if not path.exists():
        parts = Path(relative).parts
        if len(parts) >= 3 and parts[0] == "frontier_runs":
            path = ROOT / "evidence" / "summaries" / f"{parts[1]}__{parts[-1]}"
    return json.loads(path.read_text(encoding="utf-8"))


def require(actual, expected, label: str, tolerance: float = 1e-6) -> None:
    if isinstance(expected, float):
        if abs(float(actual) - expected) > tolerance:
            raise AssertionError(f"{label}: expected {expected}, got {actual}")
    elif actual != expected:
        raise AssertionError(f"{label}: expected {expected!r}, got {actual!r}")


def exact_mcnemar_two_sided(b: int, c: int) -> float:
    """Exact conditional two-sided binomial test for discordant paired outcomes."""
    n = b + c
    if n == 0:
        return 1.0
    tail = sum(math.comb(n, k) for k in range(0, min(b, c) + 1)) / (2**n)
    return min(1.0, 2.0 * tail)


def all_success_cp_lower(n: int, alpha: float = 0.05) -> float:
    """Two-sided Clopper-Pearson lower bound when all n discordant pairs agree."""
    return (alpha / 2.0) ** (1.0 / n)


def paired_counts(rows, level_key: str, left: str, right: str, pair_keys: tuple[str, ...]):
    lookup = {
        (row[level_key], *(row[key] for key in pair_keys)):
            bool(row["acquisition_gate"]["passed"])
        for row in rows
    }
    pairs = sorted({tuple(row[key] for key in pair_keys) for row in rows})
    counts = Counter()
    for pair in pairs:
        counts[(lookup[(left, *pair)], lookup[(right, *pair)])] += 1
    return counts


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="verify frozen headline values")
    parser.add_argument("--output", default="docs/KEY_RESULTS_GENERATED.md")
    args = parser.parse_args()

    exact = load("frontier_runs/exact_prompt_repeat_ab_gemma4_20260711_a/summary.json")
    contrast = load("frontier_runs/contrastive_abstraction_gemma4_20260711_a/summary.json")
    minimal = load("frontier_runs/minimal_representation_choice_gemma4_20260711_a/summary.json")
    inverse = load("frontier_runs/inverse_lookup_format_factorial_gemma4_20260711_a/summary.json")
    modular = load("frontier_runs/modular_policy_composition_gemma4_20260712_b/summary.json")
    runtime = load("frontier_runs/runtime_action_universe_replication_gemma4_20260712_a/summary.json")
    runtime_posthoc = load("frontier_runs/runtime_action_universe_replication_gemma4_20260712_a/posthoc_next_builtin_audit.json")
    source_form = load("frontier_runs/source_form_repair_factorial_gemma4_20260712_a/summary.json")
    comments = load("frontier_runs/comment_content_location_factorial_gemma4_20260712_a/summary.json")
    natural = load("frontier_runs/natural_repair_lineages_gemma4_20260712_a/summary.json")

    rich_neutral = paired_counts(
        source_form["results"], "comment", "rich", "neutral",
        ("flow", "names", "generation_seed"),
    )
    aligned_neutral = paired_counts(
        comments["results"], "content", "aligned", "neutral",
        ("location", "generation_seed"),
    )
    aligned_misleading = paired_counts(
        comments["results"], "content", "aligned", "misleading",
        ("location", "generation_seed"),
    )

    exact_pos = exact["aggregates"]["exact_2048"]["positive_mapping"]
    zero_pos = exact["aggregates"]["zero"]["positive_mapping"]
    contrast_positive = [
        row for row in contrast["fresh_audit"]["positive_implementations"]
        if row["condition"] == "true_contrast"
    ]
    protected = modular["aggregate"]["protected_control"]

    if args.check:
        require(exact_pos, 3, "exact 2048 positive mappings")
        require(zero_pos, 0, "zero-history positive mappings")
        require(len(contrast_positive), 3, "true-contrast fresh-positive implementations")
        require(minimal["counts"]["matched_context"]["selects_context_hypothesis"], 3, "context hypothesis selections")
        require(inverse["aggregate"]["forward_table"]["joint_accuracy"], 1.0, "forward-table joint accuracy")
        require(inverse["aggregate"]["reverse_table"]["joint_accuracy"], 1 / 3, "reverse-table joint accuracy")
        require(protected["fresh_wins"], 6, "protected fresh wins")
        require(protected["mean_fresh_score_valid"], 55.0783, "protected mean score", 1e-4)
        require(runtime["aggregate"]["acquisition_passes"], 0, "strict runtime replication passes")
        require(runtime_posthoc["aggregate"]["acquisition_passes"], 4, "posthoc next-normalized passes")
        require(source_form["main_effects"]["comment"]["rich"]["acquisition_passes"], 10, "rich source-form passes")
        require(source_form["main_effects"]["comment"]["neutral"]["acquisition_passes"], 0, "neutral source-form passes")
        require(comments["by_content"]["aligned"]["acquisition_passes"], 7, "aligned comment passes")
        require(comments["by_content"]["neutral"]["acquisition_passes"], 0, "neutral matched comment passes")
        require(comments["by_content"]["misleading"]["acquisition_passes"], 0, "misleading comment passes")
        require(natural["v3_aggregate"]["acquisition_passes"], 1, "natural v3 acquisition passes")
        require(dict(rich_neutral), {(True, False): 10, (False, False): 10}, "rich-neutral paired outcomes")
        require(dict(aligned_neutral), {(True, False): 7, (False, False): 3}, "aligned-neutral paired outcomes")
        require(dict(aligned_misleading), {(True, False): 7, (False, False): 3}, "aligned-misleading paired outcomes")

    lines = [
        "# Generated key results",
        "",
        "This file is generated from frozen JSON by `scripts/build_public_tables.py`.",
        "Scores are shown only with their local comparison context.",
        "",
        "| Result | Frozen value | Source |",
        "|---|---:|---|",
        f"| Exact 2,048 positive mapping policies | {exact_pos}/16 | exact-prompt A/B |",
        f"| Zero-history positive mapping policies | {zero_pos}/16 | exact-prompt A/B |",
        f"| True-contrast fresh-positive blind implementations | {len(contrast_positive)}/8 | contrastive abstraction |",
        f"| Matched-evidence context selections | {minimal['counts']['matched_context']['selects_context_hypothesis']}/3 | minimal representation choice |",
        f"| Forward-table inverse joint accuracy | {inverse['aggregate']['forward_table']['joint_accuracy']:.3f} | inverse lookup factorial |",
        f"| Reverse-table inverse joint accuracy | {inverse['aggregate']['reverse_table']['joint_accuracy']:.3f} | inverse lookup factorial |",
        f"| Protected modular fresh wins | {protected['fresh_wins']}/6 | corrected modular B |",
        f"| Protected modular mean score | {protected['mean_fresh_score_valid']:.4f} | suite local to corrected modular B |",
        f"| Strict runtime-action replication acquisition | {runtime['aggregate']['acquisition_passes']}/20 | preregistered result |",
        f"| `next`-normalized acquisition | {runtime_posthoc['aggregate']['acquisition_passes']}/20 | post-hoc audit |",
        f"| Rich-comment source-form acquisition | {source_form['main_effects']['comment']['rich']['acquisition_passes']}/20 | parents matched on 1,672 enumerated cases |",
        f"| Neutral-comment source-form acquisition | {source_form['main_effects']['comment']['neutral']['acquisition_passes']}/20 | parents matched on 1,672 enumerated cases |",
        f"| Aligned matched-comment acquisition | {comments['by_content']['aligned']['acquisition_passes']}/10 | content x location factorial |",
        f"| Neutral matched-comment acquisition | {comments['by_content']['neutral']['acquisition_passes']}/10 | content x location factorial |",
        f"| Misleading matched-comment acquisition | {comments['by_content']['misleading']['acquisition_passes']}/10 | content x location factorial |",
        f"| Natural unedited v3 acquisition | {natural['v3_aggregate']['acquisition_passes']}/{natural['v3_aggregate']['attempts']} | natural repair lineages |",
        "",
        "## Paired comment comparisons",
        "",
        "Cells are `(left only, right only, both success, both failure)`. The exact McNemar test conditions on discordant pairs; the interval is the exact 95% Clopper-Pearson interval for the left-favoring direction among discordant pairs. Generation seeds are paired, so calls are not treated as independent Bernoulli samples. Five seeds are reused across source forms/locations; these descriptive tests do not model residual within-seed clustering.",
        "",
        "| Comparison | Paired cells | Exact McNemar p | Discordant-direction 95% CI |",
        "|---|---|---:|---:|",
        f"| Rich vs neutral | (10, 0, 0, 10) | {exact_mcnemar_two_sided(10, 0):.6f} | [{all_success_cp_lower(10):.3f}, 1.000] |",
        f"| Aligned vs neutral | (7, 0, 0, 3) | {exact_mcnemar_two_sided(7, 0):.6f} | [{all_success_cp_lower(7):.3f}, 1.000] |",
        f"| Aligned vs misleading | (7, 0, 0, 3) | {exact_mcnemar_two_sided(7, 0):.6f} | [{all_success_cp_lower(7):.3f}, 1.000] |",
        "",
    ]
    output = ROOT / args.output
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text("\n".join(lines), encoding="utf-8")
    print(f"wrote {output}")
    if args.check:
        print("all frozen headline checks passed")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise

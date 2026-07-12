# Experiment lineage and audit status

## Status vocabulary

- **CONFIRMATORY**: preregistered comparison executed without a known outcome-changing protocol violation. This means confirmatory relative to its local frozen prediction, not externally replicated science.
- **EXPLORATORY**: engineering pilot, mechanism probe, or analysis not licensed for a broad claim.
- **NEGATIVE RESULT**: the preregistered or motivating success criterion was not met.
- **INVALID DUE TO HARNESS OR API ERROR**: an implementation defect prevents the planned causal interpretation.
- **POSTHOC AUDIT**: performed after the primary result was available; preserved separately.
- **SIDE BRANCH**: informative but not direct evidence for the main program-repair lineage.

Some rows carry two labels because the primary run and a later audit have
different evidential status.

## Claim-oriented lineage table

“Calls” counts planned local-model generation calls from each frozen manifest.
Evaluation-only executions are excluded. Detailed timing and token accounting
are in `docs/EXPERIMENT_COSTS.md`.

| Experiment | Question | Calls | Status | Key result | Interpretation | Included in main claim? |
|---|---|---:|---|---|---|---|
| Exact prompt repeat A/B | Can dense history elicit transferable online mapping? | 32 | EXPLORATORY | 3/16 positive under 2,048 characters vs 0/16 zero-history; all three transferred | Transferable policy precursor, not a universal length optimum | Background only |
| Contrastive abstraction | Can local code become a portable spec and blind implementation? | 50 | EXPLORATORY | True labels 3/8 fresh-positive; swapped labels 4/8 | Program semantics transferred; score-label learning not shown | Background only |
| Spec v2 revision | Do new failures revise the learned representation? | 33 | NEGATIVE RESULT | Context state 0/9 | Failure evidence was assimilated into the old global-mapping story | Yes, as negative context |
| Active diagnostics | Do model-chosen queries unlock representation revision? | 46 | NEGATIVE RESULT | Context-specific specs 0/3; no active source-policy win | Active evidence did not overcome abstraction inertia | Yes, as negative context |
| Competing hypotheses | Can minimal discriminating evidence select context state? | 9 | CONFIRMATORY | Context hypothesis 3/3; time/no-evidence abstained 3/3 | Selection succeeded once alternatives and evidence were explicit | Supporting lineage |
| Feedback ownership to policy | Can the selected representation survive implementation? | 9 | NEGATIVE RESULT | Correct update key 3/3; no fresh lineage win | Integration lost inverse control | Supporting negative |
| Invariant gate and inverse microtask | Is inverse lookup absent or merely lost in composition? | 15 | NEGATIVE RESULT / CONFIRMATORY | Gate 0/3; isolated forward/enumerated/supplied formats 24/24 | Capability existed in isolation but was composition-sensitive | Supporting mechanism |
| Corrected modular composition B | Does protected composition preserve control? | 18 | CONFIRMATORY | Protected 6/6 fresh wins; independent 0/6 valid | Human-authored invariant protection stabilized generation | Supporting engineering result |
| Concrete local repair | Can a real `idle` failure be repaired locally? | 6 | EXPLORATORY | 4/6 local repairs valid; one fresh win; partial-mapping plateau | First local repair, not yet cumulative acquisition | Supporting lineage |
| Action-universe interface and replication | Can unseen-action access enable acquisition? | 32 | EXPLORATORY / NEGATIVE RESULT / POSTHOC AUDIT | Pilot 1/4; strict replication 0/20; unchanged-source `next` audit 4/20 | Interface mattered; runtime contract changed apparent replication | Supporting lineage and limitation |
| Source-form factorial | Does inert inherited representation alter repair? | 40 | CONFIRMATORY | 20 paired rich/neutral comparisons: 10/0 discordant direction; exact McNemar `p=0.001953` | Protocol-relative causal comment effect on repair outcomes | Yes |
| Matched-comment factorial | Is the effect semantic rather than length alone? | 30 | CONFIRMATORY | Aligned 7/10; neutral 0/10; misleading 0/10; paired exact `p=0.015625` | Directional semantics mattered under matched length/word count | Yes |
| Natural v1 to v2 to v3 | Does an unedited intermediate source accumulate two repairs? | 60 | CONFIRMATORY | 1/40 v3 acquisition; 41.0448 to 56.0853 | One existence case, not a reliable autonomous process | Yes |

## Chronological main lineage

| Order | Run or document | Status | Audited result and role |
|---:|---|---|---|
| 1 | SCAR GARDEN logs and `SCAR_GARDEN_EDGE_REDESIGN_2026-07-10.md` | NEGATIVE RESULT | Long trace showed template bias, permissive parsing, and poor shift recovery; not sustained learning. Motivated strict executable artifacts. |
| 2 | `scripted_repro_20260710`, `scripted_hardened_20260710` | SIDE BRANCH | Deterministic validation of solvability, accept/reject, rollback, and hardened sandbox. |
| 3 | `llm_pilot_20260710_a/b` | EXPLORATORY | Early local-author plumbing and failure discovery; permissive or unstable, not claim-bearing. |
| 4 | `llm_hardened_qwen_20260710_a`, `llm_hardened_ornith_20260710_a` | NEGATIVE RESULT | No strict accepted improvement under the early hardened artifact contract. |
| 5 | `llm_hardened_gemma4_20260710_a` | EXPLORATORY | First genuine accepted Gemma change: public 30.86 to 41.61 and calibration 28.57 to 32.57; fresh transfer not yet the isolated endpoint. |
| 6 | `paired_gemma4_pilot_20260710_a` | NEGATIVE RESULT | Continuous/restart/notes pilot did not establish continuous-history superiority. |
| 7 | `history_dose_smoke_gemma4_20260710_a` | EXPLORATORY | N=8 candidate inverted-U: accepted 10/32 at 2,048 versus 3/32 at 8,192; explicitly an engineering smoke. |
| 8 | `history_dose_replication_gemma4_20260711_b` | NEGATIVE RESULT | N=20 did not reproduce the large sealed-score curve; 2,048 retained highest accepted count 17/80 versus 7/80 at 8,192. |
| 9 | `posthoc_accepted_artifact_transfer_20260711.json` | POSTHOC AUDIT | Common fresh suite: 2,048 accepted artifacts 16 positive/11 negative, mean gain +3.6516; exploratory mechanism audit. |
| 10 | `shared_history_gemma4_20260711_pilot_a` | EXPLORATORY | One common-donor block; coherent 2,048 arm alone produced a large accepted partial mapping gain. |
| 11 | `long_2048_lineages_gemma4_20260711_a` | NEGATIVE RESULT | Fixed and rolling memory accepted 0/32 successors; all executable proposals collapsed to the incumbent policy. |
| 12 | `history_seed_crossover_gemma4_20260711_a` | INVALID DUE TO HARNESS OR API ERROR | Planned exact condition changed a wrapper field and was not byte-exact; no planned cell improved. |
| 13 | exact replay inside history-seed crossover report | POSTHOC AUDIT | Restored byte-identical prompt produced a positive mapping policy; useful diagnostic, not planned crossover evidence. |
| 14 | `exact_prompt_repeat_ab_gemma4_20260711_a` | EXPLORATORY | Exact 2,048 prompt: 3/16 positive mapping policies; zero history: 0/16; all three transferred to a common fresh suite. First clean fresh-audited online-mapping policies. |
| 15 | `history_content_ablation_gemma4_20260711_a` | EXPLORATORY | Counterexamples carried more signal than scores alone, but validity and sample size limited causal attribution. |
| 16 | `mapping_representation_gemma4_20260711_a` | EXPLORATORY | Raw and supplied mapping representations changed generation, but correct tables alone did not reliably produce use. |
| 17 | `epistemic_framing_gemma4_20260711_a` | EXPLORATORY | Scoped instruction strongly elicited mapping policies; primarily an instruction/elicitation result. |
| 18 | `channel_factorial_gemma4_20260711_pilot_a` | SIDE BRANCH | N=2 channel pilot; executable-only produced one accepted gain, descriptive only. |
| 19 | `contrastive_abstraction_gemma4_20260711_a` | EXPLORATORY | Candidate code to local spec to blind code completed: true contrast 3/8 fresh-positive. Swapped labels 4/8 also transferred, ruling out a clean score-label-learning claim. |
| 20 | `spec_revision_v2_gemma4_20260711_a` | NEGATIVE RESULT | Nine valid spec revisions, zero context-specific state or `feedback.context`; apparent gains not attributable to new diagnostics. |
| 21 | `active_diagnostic_gemma4_20260711_a` | NEGATIVE RESULT | Active queries and typed answers produced 0/3 context-specific specs and no active source-policy win; runtime valid 18/30. |
| 22 | `minimal_representation_choice_gemma4_20260711_a` | CONFIRMATORY | Matched evidence selected context-specific mapping 3/3; time-only/no-evidence abstained 3/3. Feedback ownership remained 1/3. |
| 23 | `feedback_ownership_to_policy_gemma4_20260711_a` | NEGATIVE RESULT | Per-context and update-key representation 3/3, runtime valid 3/6, no lineage fresh win; inverse control was lost during integration. |
| 24 | `invariant_preservation_gate_gemma4_20260711_a` | NEGATIVE RESULT | 0/3 specs passed the concrete invariant gate; implementation was correctly not attempted. |
| 25 | `inverse_lookup_format_factorial_gemma4_20260711_a` | CONFIRMATORY | Forward table, candidate enumeration, and supplied lookup 24/24 joint; reverse table 8/24. Isolated capability confirmed, format-sensitive. |
| 26 | `modular_policy_composition_gemma4_20260711_a` | INVALID DUE TO HARNESS OR API ERROR | Wrong attribute-style feedback contract contaminated all intended modular comparisons. Retained as invalid run A. |
| 27 | `modular_policy_composition_gemma4_20260712_b` | CONFIRMATORY | Corrected dictionary API: protected control 6/6 fresh wins, mean 55.0783; monolithic 5/6, mean 54.0424. Protected controller was harness-authored. |
| 28 | `control_module_local_repair_gemma4_20260712_a` | EXPLORATORY | Concrete `idle` failure repaired in 4/6 attempts; 4/4 valid repairs passed local gates, but only one fresh win and all reached a partial-mapping plateau. |
| 29 | `partial_mapping_cross_model_repair_20260712_a` | NEGATIVE RESULT | Gemma acquisition 0/4. Planned Ornith/Qwen comparison was JSON-transport-confounded. |
| 30 | `posthoc_transport_audit.json` in cross-model run | POSTHOC AUDIT | Literal Python extraction: Ornith 0/4 acquisition; Qwen 0/4, only 1/4 runtime-valid. No semantic source repair was applied. |
| 31 | `action_universe_interface_factorial_gemma4_20260712_a` | EXPLORATORY | Runtime `valid_actions` yielded 1/4 acquisition and one 56.0853 policy; prompt-only and module constant 0/4. |
| 32 | `runtime_action_universe_replication_gemma4_20260712_a` | NEGATIVE RESULT | Strict preregistered endpoint: 0/20 acquisition, because five generated `next` policies were rejected by runtime. |
| 33 | `posthoc_next_builtin_audit.json` | POSTHOC AUDIT | Enabled standard builtin `next`, changed no generated source: 4/20 acquisition, four scores above 50. Final runtime contract corrected. |
| 34 | `source_form_repair_factorial_gemma4_20260712_a` | CONFIRMATORY | Eight parent forms identical on the complete 1,672-case finite test grid; rich semantic comment 10/20 acquisition versus neutral 0/20. Flow and name main effects tied 5/20. |
| 35 | `comment_content_location_factorial_gemma4_20260712_a` | CONFIRMATORY | 88-character, 15-word comments: aligned 7/10, neutral 0/10, misleading 0/10; aligned header 5/5. |
| 36 | `natural_repair_lineages_gemma4_20260712_a` | CONFIRMATORY | Unedited natural lineage observed once: 1/40 v3 acquisition passes; parent 41.0448 to child 56.0853. Rare pilot result, not reliable system behavior. |

## Exploratory side branch

| Run or document | Status | Role |
|---|---|---|
| `REPRESENTATION_LAB_PILOT_2026-07-11.md`, `representation_runs/live_representation_lab.jsonl` | SIDE BRANCH / EXPLORATORY | Residual Observatory asks Gemma to invent a state partition for anonymous binary sensors. The first live run improved fresh accuracy only from 0.4219 to 0.4531, below its acceptance threshold. It is not direct evidence for the program-repair lineage. |
| `memory_scripted_smoke_20260710` | SIDE BRANCH | Infrastructure smoke for history plumbing with scripted author. |
| `FUTURE_IDENTIFIER_SEMANTICS_BRANCH.md` | SIDE BRANCH | Proposed, not executed as written; later source-form experiments partially address it. |
| `FUTURE_REPOSITORY_NAME_BRANCH.md` | SIDE BRANCH | Proposed repository-name prior study; not executed. |

## Files without a standalone result document

Some early run directories contain manifests and raw attempts but no dedicated
result Markdown. They are retained for audit and listed above conservatively.
No public central claim depends solely on those undocumented early runs.

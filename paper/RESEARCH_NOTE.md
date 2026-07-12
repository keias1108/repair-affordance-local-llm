# Repair Affordance in Local-LLM Program Revision: An Auditable Two-Generation Case Study

## Abstract

This research note reports a sequence of local-LLM program-generation and
program-repair experiments conducted with a locally served, quantized 11.9B
Gemma-family model recorded under the Ollama tag `gemma4:12b` in
a synthetic hidden-mapping environment. The work began with history-conditioned
generation of executable online-mapping policies, progressed through
model-generated algorithm specifications, blind implementations, failed
representation revisions, modular composition, and concrete failure-conditioned
repair, and ended with controlled tests of inherited source representation.

The strongest result is deliberately narrow. One natural two-generation repair
lineage was observed in which a 12B-class local LLM fixed an initial invalid
cold-start policy, left the resulting source unedited by a human, then used a
new execution failure to produce a second repair that improved from 41.0448 to
56.0853 on the same frozen 32-episode fresh suite. Only one of forty natural v3
descendants passed the acquisition gate, so this is not a reliable autonomous
self-improvement system.

Separately, parent programs that were behaviorally identical across 1,672
enumerated test cases showed large differences in subsequent repair
probability. In a preregistered 40-call paired factorial, parents
with a semantically aligned but execution-inert fallback comment produced 10/20
successful repairs, compared with 0/20 for neutral-comment parents. A second
length- and word-count-matched study produced 7/10 successes for aligned
comments, 0/10 for neutral comments, and 0/10 for misleading comments. These
results motivate what we provisionally call **repair affordance** in this note:
the empirical probability that a parent produces a valid, useful descendant
under a frozen repair protocol. It is protocol-relative, not an intrinsic
scalar property of source code.

The package preserves preregistrations, raw summaries, successful and failed
generated programs, invalid experiments, and post-hoc runtime audits. It does
not claim completed autonomous self-improvement, general evolution, weight
learning, or a new learning algorithm.

## Motivation

Local language models can write and revise executable artifacts, but an outer
loop that repeatedly calls a model is not automatically a self-improving
system. A minimally convincing causal chain requires:

```text
failure or evaluation evidence
-> model input
-> model-generated change
-> executable behavior change
-> new evaluation
-> later evidence returned to the model
```

This project asked progressively narrower questions about that chain:

1. Can a local model generate an online command-to-motion mapping policy that
   transfers to unseen episodes?
2. Can one local model extract an algorithmic specification from candidate
   programs and another implement it without seeing the source program?
3. Can new failures cause the model to revise the representation in that
   specification?
4. Can separately generated update and control invariants be composed without
   losing one of them?
5. Can a concrete runtime failure induce a local code repair that accumulates
   across two generations?
6. Does inherited source representation affect the probability of a later
   repair even when current behavior is held fixed?

The final question emerged from negative results. Models repeatedly described
the correct intent in prose while failing to bind it to the correct executable
variable or state transition. Small differences in inherited comments and code
shape appeared to change where the next model generation searched for a repair.

## Environment and model

### Runtime

- Host: WSL2 Linux, kernel recorded as
  `Linux-6.6.87.2-microsoft-standard-WSL2-x86_64-with-glibc2.39`.
- Python: 3.12.3 for the recorded paired protocols.
- Ollama: 0.30.11.
- GPU observed during release preparation: NVIDIA GeForce RTX 5070 Ti, 16,303
  MiB VRAM, driver 610.62. Per-run GPU telemetry was not preserved.
- Primary model: a locally served 11.9B Gemma-family model, recorded under the
  Ollama tag `gemma4:12b`. The tag resolves through the local Ollama registry
  path `registry.ollama.ai/library/gemma4/12b`; this note does not assume that
  the tag is an official upstream model name.
- Model architecture reported by Ollama: `gemma4`.
- Parameters: 11.9B.
- Quantization: Q4_K_M.
- Reported context length: 262,144.
- Recorded model digest in the paired protocols:
  `4eb23ef187e2c5462566d6a1d3bbbc2f1346d0b4327cbb66d58fffbcc9b2b05c`.
- Current local model blob identifiers are recorded in
  `docs/MODEL_PROVENANCE.md`; model weights are not redistributed.

The complete local Ollama manifest and generated Modelfile are included under
`metadata/model/`. They record the model and projector blob digests, template,
renderer, parser, default parameters, and Apache-2.0 license text. The exact
upstream conversion recipe remains unavailable and is therefore not claimed.

The early paired author protocol used temperature 0.2 and a generation cap of
1,800 tokens. Later constrained module experiments used temperature 0.2 and
script-specific caps of 1,100 or 1,200 tokens. Exact parameters are in each
runner and manifest; they should not be collapsed into one global setting.
Manifest call budgets and recorded generation time/token means are tabulated in
`docs/EXPERIMENT_COSTS.md`. For orientation, the 40-call source-form phase
recorded 253.37 seconds of model-call wall time, the 30-call matched-comment
phase 186.52 seconds, and the 60-call natural-lineage phase 382.83 seconds.
Evaluation subprocess time was not recorded consistently and is not included.

### Synthetic task

The main `frontier_garden` task presents contextual hidden command-to-motion
permutations, unannounced regime changes, public development suites, hidden
calibration suites, and frozen fresh suites. Generated Python policies are
validated and executed in subprocesses with resource limits. Evaluation reports
include control prediction, target achievement, shift detection, recovery,
exploration, and calibration components, with a maximum aggregate score of 95.

Many later comparisons use the same 32-episode, 80-step-per-episode suite with
digest `ac2427e2b7063bc4`. Earlier stages use different suite digests. Scores are
compared only within a common suite or against a source re-evaluated on that
suite.

### Sandbox correction

The initial policy sandbox omitted the standard pure Python builtin `next`.
This omission caused five generated policies in a preregistered replication to
fail before their exploration logic executed. The strict preregistered result
was 0/20 acquisition passes. A clearly labeled post-hoc audit enabled `next`
without editing generated source and found 4/20 algorithmic passes. `next` is
included in the final documented runtime contract. Both results are preserved.

## Experimental lineage

### 1. From SCAR GARDEN to a strict executable-artifact task

The original SCAR GARDEN trace preserved prediction errors in a partially
observed control world. A 160-step run showed strong template bias, permissive
schema repair, and poor recovery. It was treated as a negative prototype rather
than evidence of learning. The project then introduced `frontier_garden` so
that generated policies, not harness adaptation, carried improvements.

Scripted policies established solvability and the accept/reject/rollback path.
Early strict local-model runs found the first genuine accepted Gemma change
while Qwen3.5 4B and Ornith 9B did not improve under the same artifact contract.

### 2. History-conditioned online mapping and fresh transfer

An N=8 history-dose smoke produced a non-monotonic candidate curve, with a
2,048-character condition accepting 10/32 candidates versus 3/32 at 8,192
characters. An N=20 replication did not reproduce the large sealed-score curve:
mean audit scores were 31.0366, 30.9634, 31.9681, and 31.4511 for 0, 512, 2,048,
and 8,192 characters. The 2,048 condition nevertheless retained the highest
accepted-candidate count, 17/80 versus 7/80 at 8,192. These studies are
exploratory and are not a main claim of this note.

The cleanest early transfer result came from a byte-verified repeated A/B test
of the original dense 2,048-character prompt. It generated positive executable
mapping policies in 3/16 calls versus 0/16 under zero history. All three
positive policies transferred to a common unseen 32-episode suite:

| Artifact | Fresh score | Motion accuracy | Target rate |
|---|---:|---:|---:|
| Baseline | 31.3462 | 0.2508 | 0.2559 |
| Exact 2,048, policy 1 | 36.0900 | 0.2727 | 0.4609 |
| Exact 2,048, policy 2 | 39.0450 | 0.5301 | 0.3180 |
| Exact 2,048, policy 3 | 40.7580 | 0.4906 | 0.4496 |

The third policy updated a command-to-motion map from feedback, inverted the map
to select a command for the requested target motion, and used the same map for
prediction. This was the first clean fresh-audited transferable online-mapping
policy in the project.

### 3. Candidate code to local specification to blind implementation

The contrastive-abstraction pilot tested:

```text
candidate programs
-> local Gemma algorithm specification
-> separate blind Gemma implementation
-> development gain
-> fresh transfer
```

All 16 abstraction calls produced schema-valid specifications. Under correctly
labeled success/failure contrasts, 3/8 blind implementations were runtime-valid,
development-positive, and fresh-positive, scoring 42.6488 to 45.1391 against a
29.5192 baseline on that experiment's suite. However, swapped outcome labels
also produced 4/8 transferable implementations. The model often trusted source
semantics over the supplied score labels. Therefore the experiment supports
transferable program abstraction, but not outcome-label-driven contrastive
learning.

### 4. Failed specification revision and active diagnosis

Nine spec-v2 revisions were schema-valid, but none introduced context-specific
state or `feedback.context`. Redacted diagnostics often performed as well as or
better than full diagnostics, and compiler resampling explained apparent gains.

In the active-diagnostic pilot, the local model selected queries and received
typed answers, but active-answer, random-answer, no-answer, and full-diagnostic
conditions all produced 0/3 context-partitioned specifications. Runtime validity
was 18/30, and no valid active policy beat its own source v1. The model accepted
evidence while assimilating it into the prior global-mapping story.

### 5. Supplied competing hypotheses and minimal evidence

When two explicit hypotheses were supplied—global mapping changing over time
versus context-specific mappings—and a minimal matched table held regime and
command fixed while varying context, all 3/3 lineages selected the
context-specific hypothesis and per-context state. Time-only and no-evidence
conditions abstained 3/3. Feedback ownership remained weaker: only 1/3 assigned
feedback to the previous action's context in the first minimal test.

A follow-up produced correct update-key rules in 3/3 and per-context state in
3/3, but only 3/6 implementations were runtime-valid and none beat source v1.
World-model prediction improved while inverse action selection was lost.

### 6. Inverse control as an isolated capability

An invariant gate required the model to preserve both context-correct updates
and forward-map inversion. All three specifications failed a concrete forward
mapping example, so no implementation calls were allowed. A smaller inverse
lookup factorial then showed that the isolated operation was available but
format-sensitive:

| Representation | Joint action-and-prediction accuracy |
|---|---:|
| Forward table | 24/24 (100%) |
| Reverse table | 8/24 (33.3%) |
| Candidate enumeration | 24/24 (100%) |
| Supplied lookup | 24/24 (100%) |

The bottleneck was therefore not absence of inversion in isolation, but
composition and preservation across a longer generated policy.

### 7. Modular composition, invalid run A, and corrected run B

Modular composition A was invalid because the prompt encouraged attribute-style
`feedback.context` while the runtime supplied dictionaries; all key conditions
were contaminated by the API mismatch. The run is retained but excluded from
positive claims.

Corrected run B specified the dictionary API and used black-box gates:

| Condition | Runtime valid | Fresh wins | Mean valid score | Mean target rate |
|---|---:|---:|---:|---:|
| Monolithic | 5/6 | 5/6 | 54.0424 | 0.5715 |
| Protected control | 6/6 | 6/6 | 55.0783 | 0.6133 |
| Independent modules | 0/6 | 0/6 | n/a | n/a |

The protected controller was harness-authored, so this is an engineering result
about invariant preservation, not autonomous model improvement. Independent
control modules all returned invalid `idle` in the unknown state.

### 8. Concrete local repair and the partial-mapping plateau

Gemma repaired the `idle` cold-start failure in 4/6 attempts; all four valid
repairs passed cold-start, ownership, and known-mapping gates. Only 1/4 improved
on the fresh suite. The new controllers learned one command and then repeated
it, producing high motion prediction but roughly 25% target achievement.

Gemma, Ornith, and Qwen were then given the partial-mapping failure. No model
passed acquisition. Ornith and Qwen initially returned Python rather than the
requested JSON, so their planned comparison was transport-confounded. A
post-hoc literal-code extraction retained the negative acquisition result but
is exploratory.

Providing `valid_actions` at runtime yielded the first v3 acquisition pass in
1/4 Gemma attempts. That policy scored 56.0853, +15.0405 over its paired v2 and
+1.0070 over the protected-controller reference on the same suite. A 20-call
replication strictly produced 0/20 passes because five otherwise executable
repairs used the unavailable builtin `next`. The post-hoc compatibility audit
found 4/20 passes after enabling `next` with generated source unchanged.

### 9. Behaviorally identical source-form experiments

Eight v2 source forms were exhaustively checked on 1,672 context, target, and
partial-mapping cases and produced identical outputs. They varied only in a
semantic versus neutral comment, early-return versus joined control flow, and
meaningful versus opaque identifiers. With shared seeds:

| Factor | Level A | Passes | Level B | Passes |
|---|---|---:|---|---:|
| Comment | Semantically aligned | 10/20 | Neutral | 0/20 |
| Control flow | Early return | 5/20 | Joined | 5/20 |
| Identifiers | Meaningful | 5/20 | Opaque | 5/20 |

A second experiment matched comments at exactly 88 characters and 15 words:

| Comment content | Acquisition passes | Executable `valid_actions` access |
|---|---:|---:|
| Aligned | 7/10 | 7/10 |
| Neutral | 0/10 | 0/10 |
| Misleading | 0/10 | 2/10 |

The aligned header condition passed 5/5, while the aligned local-branch comment
passed 2/5. Misleading comments sometimes caused code changes or runtime
collapse but never systematic acquisition. This supports a directional semantic
effect, not a generic benefit from comment length or task vocabulary.

Generation seeds were paired across source conditions, and all source-form
variants were derived from a common base program. The 40 calls are therefore
not treated as 40 independent Bernoulli observations. In the primary rich
versus neutral comparison, the 20 matched pairs comprised 10 rich-only
successes, 0 neutral-only successes, 0 successes in both, and 10 failures in
both. The two-sided exact McNemar test is \(p=0.001953\). Conditional on the 10
discordant pairs, all 10 favored the rich condition (exact 95% binomial interval
for that direction: 0.692 to 1.000).

The matched-comment study used the same paired logic. Aligned versus neutral
had 7 aligned-only successes, 0 neutral-only successes, 0 successes in both,
and 3 failures in both (two-sided exact McNemar \(p=0.015625\)); aligned versus
misleading had the same 7/0/0/3 table. Conditional on the seven discordant
pairs, the exact 95% interval for the aligned direction is 0.590 to 1.000.
These small-sample tests describe the paired outcomes; raw counts and effect
direction remain primary, and no independent-40-trial inference is made. The
20 source-form pairs reuse five generation seeds across four flow/name forms,
and the 10 matched-comment pairs reuse five seeds across two locations. The
reported McNemar values do not model this residual seed clustering and should
be read as descriptive paired analyses, not population-level significance.

### 10. Natural unedited v1 to v2 to v3 lineage

Twenty v2 repairs were generated from one frozen v1. Sixteen were runtime-valid
canonical one-command local optima, comprising fourteen unique source texts.
Eight unique parents were selected by behavior and source digest only; comments
were not used for selection. Each parent produced five v3 descendants under new
shared seeds.

Only 1/40 descendants passed acquisition. Its parent, generated under seed
2043822850, contained the unedited model-generated comment:

```python
# Cold start/missing mapping: pick a valid motion as the command to trigger feedback
```

Its successful descendant, generated under seed 1069528577, added an executable
unseen-command set difference, covered all commands in four feedback actions,
and improved from 41.0448 to 56.0853. No human edited the intermediate v2
source. The harness still supplied both failure reports, behavioral selection,
and the runtime action-set interface.

The natural and controlled evidence have different roles. In the controlled
experiment, comment manipulation causally changed the observed repair-outcome
distribution under the frozen protocol. In the natural lineage, a
model-generated aligned comment co-occurred with the only successful lineage.
It is not established that this comment alone caused the natural descendant to
succeed.

![Two-panel overview of the natural lineage and matched comment control](figures/repair-lineage-and-comment-control.svg)

**Figure 1.** Panel A traces the single natural v1 to v2 to v3 cumulative
lineage. Panel B reports paired comment-content outcomes among parents matched
over the complete 1,672-case finite test grid used in this study.

## Main results

The evidence supports three bounded results:

1. A local Gemma generated transferable online-mapping policies and later
   transmitted an algorithmic abstraction through a natural-language
   specification to a blind local implementation.
2. Behaviorally inert source semantics caused large changes in later repair
   probability under controlled, paired generation.
3. One unedited natural two-generation lineage accumulated two concrete repairs
   and achieved a large same-suite fresh gain.

The evidence does not support reliable autonomous self-improvement. Natural v3
success occurred once in forty descendants.

## Natural v1 → v2 → v3 lineage

The successful files are included verbatim under
`frontier_runs/natural_repair_lineages_gemma4_20260712_a/`. The lineage can be
audited at three levels:

- source inheritance: the v2 file embedded in the v3 prompt matches the saved
  parent source;
- behavioral inheritance: known inverse control remained correct;
- cumulative repair: the v3 added unseen-command acquisition and improved on a
  frozen common suite.

This is program repair through in-context generation, not model-weight
learning. “Generation” refers to artifact lineage, not biological reproduction
or parameter evolution.

## Behaviorally identical source-form experiments

The source-form experiments distinguish **current fitness** from what we use as
the provisional term **repair affordance**. Current fitness is measured by
present execution. Repair affordance is operationalized as descendant success
probability under a frozen failure-conditioned repair protocol.

The aligned comment did not encode the final set-difference expression. It
preserved concepts—missing mapping, valid action or motion, and feedback—that
later evidence could extend. Neutral comments preserved the local optimum.
Misleading comments increased mutation or instability in some cells but biased
away from useful unseen-command selection.

The natural lineage study is consistent with this interpretation but too sparse
to establish causality: broad feedback-oriented parents produced 1/10 passes
versus 0/30 for others, with only one successful parent. The aligned comment
co-occurred with that lineage; the controlled intervention, not this single
observation, identifies a comment effect.

## Negative results and failed hypotheses

- The original SCAR GARDEN long trace did not demonstrate sustained learning.
- The N=20 history-dose replication did not reproduce the large N=8 sealed-score
  curve.
- A long 2,048-character lineage accepted 0/32 successors; all executable
  candidates collapsed to the incumbent phenotype.
- New failure diagnostics did not create a context-specific spec v2.
- Active diagnostic queries did not break global-mapping abstraction inertia.
- Correct context representation did not survive composition with inverse
  control.
- Model-generated invariant descriptions failed concrete forward-map examples.
- Cross-model partial-mapping repair produced 0 acquisition passes.
- Most natural descendants did not exploit their inherited representation.

These failures are part of the result, not discarded pilot debris.

## Invalid experiments and harness corrections

1. **Modular composition A:** invalid due to an attribute-versus-dictionary API
   mismatch. Corrected run B is separate.
2. **History-seed crossover:** the planned “exact” condition changed a wrapper
   field and therefore was not an exact prompt replay; a later exact replay is a
   post-hoc diagnostic.
3. **Runtime action-universe replication:** the preregistered 0/20 result is
   preserved. The 4/20 reinterpretation is a post-hoc runtime compatibility
   audit after enabling `next` without source edits.
4. **Cross-model repair:** Ornith and Qwen JSON transport failure is separated
   from a post-hoc literal-Python extraction audit.
5. **Residual Observatory:** anonymous-sensor representation invention is an
   exploratory side branch, not direct evidence for the main program-repair
   lineage.

## Interpretation: current fitness vs repair affordance

Artifact selection normally ranks current scores. These experiments show that
artifacts matched over the complete finite test grid can differ in how later model calls transform
new evidence into code. A useful artifact ecology may therefore need two
measurements:

```text
current fitness = present policy performance
repair affordance = empirical probability of valid useful descendants
```

Repair affordance is protocol-relative rather than an intrinsic scalar property
of source code. Here it is a joint property of the parent source, repair prompt,
model, runtime interface, and supplied failure report. Changing any component
changes the estimand.

Repair affordance should be measured from held-out offspring outcomes, not
inferred from attractive comments alone. Otherwise human interpretation simply
becomes another hidden gold specification.

## Limitations

- One primary model and one synthetic task family dominate the main evidence.
- The natural cumulative lineage succeeded only once in forty descendants.
- Model calls are not byte-deterministic even with repeated prompt and nominal
  seed.
- Small factorial cells limit statistical generalization.
- Compiler and runtime invalidity are frequent and condition-dependent.
- The harness diagnoses failures, supplies candidate representations in some
  studies, and supplies `valid_actions` in the final repair ecology.
- Comments were character- and word-count matched, not tokenizer-frequency
  matched.
- The selected natural-lineage association is observational; only the controlled
  source-form studies isolate comment changes.
- Scores from different suite digests are not directly comparable.
- The package records the complete local Ollama manifest, model/projector
  digests, generated Modelfile, template, parameters, and license. The exact
  upstream conversion recipe and whether `gemma4:12b` should be treated as an
  official upstream name remain unresolved; it is reported only as a local tag.
- No confirmatory run on another model or task generator has been completed.

## Reproduction instructions

The compact release contains the research note, preregistrations, central
summary JSON, direct successful-lineage evidence, representative failures, and
a table-regeneration script. Basic validation:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python scripts/build_public_tables.py --check
sha256sum -c SHA256SUMS
```

Re-running LLM generations requires the optional full source archive, Ollama
0.30.11, the exact local model artifact or a documented substitute, and
substantially more time. Table regeneration and lineage-source inspection do not
require model calls. Full instructions and the distinction between evidence
verification and full rerun are in `docs/REPRODUCTION_GUIDE.md`.

## Open questions

1. Does repair affordance transfer to held-out generation seeds and hidden
   mappings after parent selection?
2. Can a model deliberately preserve prospective repair structure without a
   human specifying the useful concepts?
3. Do other local models show the same source-semantic sensitivity?
4. Can compiler reliability be improved without supplying the algorithm?
5. Can repair affordance be estimated cheaply enough to enter an outer-loop
   selection objective?
6. Does the phenomenon survive behavior-preserving AST normalization and
   tokenizer-matched source controls?

## Ethics and disclosure

The experiments use synthetic environments and contain no human-subject data.
Generated programs execute in a restricted local sandbox. The work should not
be used to infer safety, autonomy, or real-world reliability of local language
models.

OpenAI Codex was used interactively for code development, experiment design,
analysis, and preparation of this research package. A separate web-based GPT
system was consulted during parts of the exploratory interpretation. The named
human author remains responsible for the claims, release contents, licensing,
and final verification. Model-generated text and code are preserved as research
artifacts where relevant.

## Artifact availability

This document accompanies local release candidate `zenodo_v0_1`. A Zenodo DOI,
public repository URL, publication date, and DOI will be added only after human
review and upload. Original project materials in this package are released
under Apache-2.0. No model weights, credentials, or private user data are
included.

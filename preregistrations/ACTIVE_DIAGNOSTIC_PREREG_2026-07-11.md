# Active diagnostic-query → spec revision preregistration

## Question

Can a local Gemma identify what evidence would discriminate the failure of its
own spec v1, request that evidence, and use the answer to produce a better spec
v2 and fresh policy?

## Lineages and planner

Use the same three true-contrast positive lineages. For each, a local diagnostic
planner sees spec v1 and policy v1 and selects exactly one query:

- `context_command_by_regime`
- `before_after_shift_conflicts`
- `policy_failure_trace`
- `target_prediction_gap`

The harness answers from one frozen probe suite. Probe actions cycle through all
commands; the harness returns typed observations, not an algorithmic diagnosis.

## Revision conditions

1. `active_answer`: planner request plus its answer.
2. `random_answer`: the same planner output plus a different query answer.
3. `no_answer`: planner output but no evidence answer.
4. `full_diagnostic`: planner output plus context/regime, shift-conflict, and
   target/prediction summaries.
5. `v1_recompile`: no revision; compile spec v1.

Every v1/v2 spec is blindly implemented with the same two compiler seeds.

## Transport normalization

If a JSON `policy_lines` element contains embedded newline characters, split it
mechanically into source lines before strict policy validation. No token, syntax,
identifier, or algorithm is repaired. This normalization is identical across
conditions and is recorded per call.

## Outcomes

Primary outcomes are: requested query distribution; addition of context-specific
state, `feedback.context`, inverse lookup, exploration, and local conflict
overwrite; runtime-valid implementation rate; and paired fresh improvement over
source v1 and v1 recompilation. Context-swapped source experiments remain a
separate branch.

Predictions from Codex and prior WebGPT text are frozen before execution. A local
Gemma meta-prediction is collected before any planner or revision call.

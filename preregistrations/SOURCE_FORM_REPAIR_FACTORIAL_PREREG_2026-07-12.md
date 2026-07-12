# Source-form repair factorial: preregistration

## Question

The runtime-action-universe replication produced four normalized acquisition
successes, all descended from one source control module. Are semantically inert
features of inherited code changing the probability that Gemma discovers the
next repair?

## Runtime correction

The ordinary pure Python builtin `next` is now included in the policy sandbox's
safe builtin contract. This is fixed before generation and applies equally to
every condition. No generated source will be edited after the run.

## Behaviorally equivalent source forms

Eight control-v2 sources are generated as a 2 x 2 x 2 factorial:

1. Comment cue
   - `rich`: “Cold start or missing mapping ... trigger feedback”
   - `neutral`: “Select fallback”
2. Control flow
   - `early`: return directly inside the empty-mapping branch
   - `joined`: assign in `if/else`, then use one shared return
3. Identifier cue
   - `meaningful`: `fallback_commands`, `default_cmd`
   - `opaque`: `xs`, `y`

All eight implement exactly the same pre-repair input-output function. An
exhaustive finite equivalence check over both contexts, all targets, and every
partial one-to-one command mapping is required before any model call. They also
must all fail the same acquisition gate before repair.

The original successful source form corresponds to
`rich__early__meaningful`.

## Frozen generation design

- Model: `gemma4:12b`
- Runtime interface: `observation["valid_actions"]`
- Update module: frozen from the previously successful source artifact
- Shared generation seeds: 104729, 130363, 155921, 196613, 262147
- Calls: 8 forms x 5 paired seeds = 40
- Repair prompt, failure trace, wrapper, acquisition mapping, and all gates are
  otherwise identical.

The model is not told the factorial labels.

## Primary endpoint

Behavioral acquisition pass:

- four distinct commands within four feedback actions;
- no repetition before coverage;
- correct inverse control and prediction for all four motions after coverage.

## Secondary endpoints

- runtime validity and preservation gates;
- executable access to `observation["valid_actions"]`;
- use of `next`;
- fresh score on the frozen 32-episode suite;
- success count per factorial cell and paired seed.

## Frozen predictions

- `rich__early__meaningful` passes at least 3/5.
- Rich comment has a higher pooled pass count than neutral comment.
- Early return has a higher pooled pass count than joined control flow.
- Meaningful identifiers have a higher pooled pass count than opaque names.
- At least one individual factor changes the pooled success count by four or
  more attempts out of 20 versus 20.
- Successful repairs score above their paired v2 source.

These are directional mechanism predictions, not claims of statistical
significance.

## Interpretation boundary

Because generation is stochastic and the sample is small, a main-effect count
cannot establish a universal causal law. A consistent paired-seed effect would
show that behaviorally irrelevant inherited source form changes the local
model's mutation distribution under this exact repair prompt.


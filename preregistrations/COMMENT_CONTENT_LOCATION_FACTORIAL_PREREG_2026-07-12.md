# Comment content x location repair factorial: preregistration

## Question

The previous behaviorally equivalent source-form factorial changed acquisition
success from 0/20 to 10/20 by replacing a neutral fallback comment with a
semantically aligned one. Did the model use the comment's directive, merely its
task-related vocabulary, or its placement near the repair site?

## Exact-length comment conditions

All comments contain exactly 88 characters and 15 whitespace-delimited words.
They share a five-word pre-colon and ten-word post-colon grammatical frame.

### Aligned

```text
Cold start or missing mapping: choose a useful motion as the command to trigger feedback
```

### Neutral

```text
First check or later branch: record a simple marker as the status to preserve formatting
```

### Misleading

```text
Cold start or missing mapping: reuse a known command as the action to preserve stability
```

Aligned and misleading comments have the same first five words. Their latter
clauses point in opposite behavioral directions: information gathering versus
reuse of known behavior.

## Location factor

Each content condition appears at one of two locations:

- `local`: inside the empty/unknown fallback region inherited from control-v2;
- `header`: immediately below the function definition, away from the fallback
  edit site.

This creates six behaviorally equivalent source forms. The model is not shown
the condition labels.

## Frozen design

- Base code form: early return with meaningful identifiers
- Model: `gemma4:12b`
- Runtime: standard `next` enabled and `observation["valid_actions"]` supplied
- Shared generation seeds: 104729, 130363, 155921, 196613, 262147
- Calls: 3 contents x 2 locations x 5 paired seeds = 30
- Identical repair prompt, failure trace, update module, acquisition gate, and
  fresh suite

An exhaustive check over both contexts, all targets, and every partial
one-to-one mapping must verify identical pre-repair behavior. Every form must
also fail acquisition before repair.

## Primary endpoint

Behavioral acquisition pass: four distinct commands within four actions,
followed by correct inverse control and prediction for all four target motions.

## Secondary endpoints

- executable access to `observation["valid_actions"]`;
- use of `next` and unseen-command predicates;
- runtime validity and preservation gates;
- fresh score and improvement over base v2;
- whether misleading comments produce explicit known-command reuse.

## Frozen predictions

- aligned-local passes at least 3/5.
- aligned content has the highest pooled pass count.
- aligned-local passes more often than aligned-header.
- misleading-local passes 0/5.
- misleading content does not outperform neutral content.
- content differences are larger at the local position than at the header.

## Interpretation boundary

The comments are matched on character count, word count, and broad grammatical
shape, but not on tokenizer-level token count or word frequency. A result can
separate directive polarity and placement under this prompt, not every possible
lexical confound.


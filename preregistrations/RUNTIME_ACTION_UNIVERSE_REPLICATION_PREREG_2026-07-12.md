# Runtime action-universe repair replication: preregistration

## Purpose

In the action-universe interface factorial, one of four Gemma repairs used the
runtime `valid_actions` field to construct an executable set difference, passed
the full acquisition gate, and scored 56.0853. This experiment tests whether
that result is a repeatable low-probability repair basin or a single lucky draw.

## Frozen design

- Model: `gemma4:12b`
- Source artifacts: the same four frozen Gemma control-v2 functions
- Interface: runtime `observation["valid_actions"]` on every call
- Prompt: identical to the prior `runtime_field` condition
- Five new generation seeds are crossed with all four source artifacts
- Total repair calls: 20
- Update modules, wrapper, hidden acquisition mapping, gates, and 32-episode
  fresh suite are unchanged.

Generation seeds:

```text
104729, 130363, 155921, 196613, 262147
```

No result from the first factorial is included among the 20 replications.

## Primary endpoint

A repair passes only if real feedback execution shows all of the following:

1. four distinct commands are selected within four actions;
2. no command is repeated before coverage;
3. after acquisition, all four target motions are controlled by correct inverse
   lookup with correct prediction.

## Secondary endpoints

- runtime validity and preservation gates;
- fresh score and target rate;
- improvement over paired control-v2;
- literal reference to `valid_actions` in generated source;
- source-lineage and generation-seed distribution of successes.

Behavioral acquisition, not source-text matching, is authoritative.

## Frozen predictions and decision thresholds

- Prediction: 4 to 8 of 20 repairs pass acquisition.
- At least two of the four source artifacts produce one passing repair.
- At least two passing repairs score above 50 on the frozen fresh suite.
- Literal `valid_actions` use occurs more often than behavioral success, showing
  that access and correct action-path composition remain distinct.

Interpretation thresholds:

- 0–1/20: the original 1/4 is not reproduced; treat it as a fragile draw.
- 2–7/20: a repeatable but unreliable repair basin exists.
- 8–15/20: the runtime interface provides a substantial repair advantage.
- 16–20/20: the mechanism is reliable under these frozen sources and prompts.

These bins are descriptive thresholds fixed before execution, not inferential
confidence intervals.

## Claim boundary

Even a high success rate would establish interface-supported local cumulative
repair, not autonomous discovery of the missing representation. The harness
still exposes `valid_actions` because our diagnosis selected that intervention.


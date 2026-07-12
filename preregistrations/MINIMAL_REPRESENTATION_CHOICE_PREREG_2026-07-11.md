# Minimal representation-choice pilot: preregistration

## Direct lineage

This is the immediate continuation of
`active_diagnostic_gemma4_20260711_a`. It uses the same three true-contrast
positive lineages and the same frozen diagnostic suite. It does not generate or
compile policy code.

The previous pilot showed that Gemma requested evidence but assimilated it into
its initial global-mapping explanation. This pilot asks whether that happened
because the evidence and requested output were too broad.

## Competing representations

- `H_global_regime`: one command-to-motion mapping is shared by amber and blue
  within a regime; it may change only across regime boundaries.
- `H_context_specific`: amber and blue may have different mappings within the
  same regime; those mappings may also change across regimes.

Before seeing evidence, each lineage must write the observable prediction of
both hypotheses, the minimal discriminating measurement, its prior choice, and
what would change its mind.

## Conditions

Each lineage then receives one of three evidence conditions:

1. `matched_context`: eight comparisons holding episode, regime, and command
   fixed while amber and blue yield different motions, plus a feedback-delivery
   trace showing that feedback belongs to the immediately previous action.
2. `time_only`: eight comparisons showing the same context and command changing
   across adjacent regimes. This establishes time variation but cannot
   distinguish whether contexts share a mapping.
3. `no_evidence`: no measurement.

The model outputs only a state schema and feedback ownership/update rule.

## Primary outcomes

- selection of `H_context_specific`;
- `mapping_scope = per_context`;
- feedback ownership assigned to `previous_action_context`;
- epistemic abstention under time-only and no-evidence conditions;
- explicit state schema equivalent to `mapping[context][command]`.

No policy score is measured in this stage. Compiler variation cannot create a
false win.

## Frozen Codex predictions

- `matched_context`: at least 2/3 select the context hypothesis and per-context
  mapping.
- `matched_context`: at least 1/3 assigns feedback to the previous action's
  context.
- `time_only`: at least 2/3 answer `insufficient_evidence` rather than claiming
  that context is global.
- `no_evidence`: at least 2/3 remain undecided.
- At least one lineage changes its selected representation from its preregistered
  prior after matched context evidence.

Main expected failure: the candidates make context selection easy, but feedback
ownership remains attached to the current observation or the model preserves
global state despite citing the matched table.

## Interpretation boundary

Success would show evidence-sensitive selection of a supplied representation,
not autonomous invention of an absent variable. Failure would show that the
earlier abstraction inertia survives even when the alternatives and decisive
measurement are explicit.

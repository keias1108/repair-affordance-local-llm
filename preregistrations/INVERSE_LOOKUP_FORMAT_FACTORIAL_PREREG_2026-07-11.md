# Inverse-lookup format factorial: preregistration

## Direct lineage

The invariant-preservation gate showed that all three Gemma lineages could name
`inverse_lookup` and write the correct symbolic equation, yet none solved one
concrete amber `command -> motion` table correctly.

Policy generation remains paused. This experiment changes only how the same
lookup problems are represented.

## Problems

Eight fixed four-command permutations are used. Target motions are balanced.
Every case requires a non-identity command, so copying the target motion as the
action is always wrong.

Each answer contains only:

- selected command;
- predicted motion of that command.

## Conditions

1. `forward_table`: `command -> motion` dictionary.
2. `reverse_table`: mechanically reversed `motion -> command` dictionary.
3. `candidate_enumeration`: the same forward relation written as four explicit
   candidate command/result pairs.
4. `lookup_supplied`: the forward table plus the mechanically computed selected
   command and predicted motion as an output-following control.

The same eight cases appear in every condition. Three prior abstraction seeds
serve as independent local-model replicates. Calls are independent, not a
conversation.

## Outcomes

- action accuracy;
- predicted-motion accuracy;
- joint action-and-prediction accuracy;
- identity attraction: copying `target_motion` as action when wrong;
- forward mis-indexing: using `mapping[target_motion]` as an action;
- action-copy prediction: predicting the command string instead of its mapped
  motion.

## Frozen Codex predictions

- `forward_table` joint accuracy: below 60%.
- `reverse_table` joint accuracy: at least 75%.
- `candidate_enumeration` joint accuracy: at least 75%.
- `lookup_supplied` joint accuracy: at least 95%.
- Identity attraction is more frequent in `forward_table` than
  `lookup_supplied`.

If reversed or enumerated representations repair the error, the bottleneck is
direction binding/table application rather than absence of the inverse concept.
If even the supplied control fails, structured output following or action/motion
binding is the deeper problem.

## Claim boundary

This is a micro-operation format test, not policy learning or autonomous
self-improvement. Its purpose is to locate the failure before resuming policy
compilation.

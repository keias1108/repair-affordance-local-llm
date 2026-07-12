# Contrastive abstraction → blind implementation preregistration

## Question

Can Gemma 4 12B compare successful and failed executable policies, extract the
algorithmic difference into a structured improvement specification, and enable
a separate blind Gemma call to implement a transferable improvement?

## Frozen contrast set

Three distinct development-positive policies and three distinct runtime-valid
negative policies are selected from the completed exact-prompt A/B run. The
abstraction model sees anonymized policy source, calibration score/delta, and an
outcome label. It does not see the original prompt condition. The implementation
model sees only the weak baseline, policy API, and one generated spec.

## Abstraction conditions

1. `true_contrast`: all six policies with correct higher/lower outcomes.
2. `swapped_outcomes`: the same six sources with higher/lower labels and score
   records exchanged between paired success and failure policies.
3. `success_only`: the three successful policies and outcomes.
4. `failure_only`: the three failed policies and outcomes.
5. `codex_gold`: a fixed upper-bound spec distilled from previous experiments;
   no abstraction-model call.

Four abstraction seeds are crossed with the first four conditions. Every
resulting spec is independently implemented with two fixed implementation
seeds. The gold spec is also implemented with those two seeds. Total budget is
16 abstraction calls plus 34 implementation calls.

## Structured spec

The abstraction output must contain only typed algorithm fields:
`observed_failure`, `causal_difference`, `state_to_maintain`, `update_rule`,
`action_rule`, `prediction_rule`, `unknown_case_rule`, `invalidation_rule`,
`preserve`, `discard`, and `evidence`. It must not emit executable source.

## Outcomes

Primary outcomes are runtime-valid positive implementation rate and fresh-suite
transfer by abstraction condition. Secondary outcomes are spec contract
validity, executable-source diversity, target rate, motion accuracy, and whether
swapped labels reverse or destroy the useful abstraction.

This is an exploratory system-identification pilot. The contrast policies come
from one task family, abstraction and implementation samples are noisy, and the
gold spec is an externally supplied upper bound rather than a fair model-only
condition.

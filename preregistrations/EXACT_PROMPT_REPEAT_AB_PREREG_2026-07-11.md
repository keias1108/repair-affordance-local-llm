# Exact-prompt repeated A/B preregistration

## Question

Does the original dense 2,048-character history prompt increase the probability
of a runtime-valid positive mapping policy relative to no submission history?

## Conditions

- `exact_2048`: the original history object, including memory-protocol label,
  character counts, digest, and body. The complete user prompt must have SHA-256
  `f68c05acecde410ce8518e9e9ac4c5ad17399bcb53bc41509b4bb6f81023ee87`.
- `zero`: `RECENT SUBMISSION HISTORY` is an empty JSON array. All preceding and
  following prompt sections, the system message, starting artifact, reports,
  model parameters, and evaluation suites are unchanged.

## Sampling

Eight nominal generation seeds are used, including the original successful seed
`684755460`. Each seed is repeated twice in both conditions, yielding 32 author
calls. Condition order alternates within seed-repeat blocks. The repeat is
necessary because an exact prompt-and-seed replay already produced a different
raw response, so the Ollama path is not byte deterministic.

## Outcomes

Primary descriptive outcomes:

1. runtime-valid positive proposal rate, where positive means calibration gain
   greater than the frozen acceptance epsilon of 0.05;
2. runtime-valid proposal rate;
3. author-contract validity rate.

Secondary outcomes are calibration-gain distribution, unique executable policy
digests, and positive policies containing feedback-based command/motion mapping
logic. Failed author calls retain their failure status and are not counted as
baseline successes.

This is an engineering pilot. Eight nominal seeds and two repeats do not support
a broad scaling-law claim, and repeated GPU sampling may not be statistically
independent.

# Modular policy composition B: corrected replication preregistration

## Why replication B is required

Run A is invalid for comparing modular conditions. Its generated-module
contract used object-style `feedback.context`, while the actual runtime passes a
Python dictionary. All six update modules followed that erroneous contract and
failed uniformly. Its update gate also inspected an undeclared internal
attribute name.

Run A remains unchanged and archived.

## Frozen corrections

Replication B changes only interface correctness and gate observability:

1. Contracts state exact Python dictionary types.
2. All examples use `feedback["context"]`, `feedback["command"]`,
   `feedback["motion_signal"]`, `observation["context"]`, and
   `observation["target_motion"]`.
3. Attribute access such as `feedback.context` is explicitly forbidden.
4. The ownership gate is black-box. It first teaches a complete amber identity
   mapping, then delivers a blue `up -> left` feedback item beside an amber
   observation. It checks that amber still selects `left` for target `left` and
   blue selects `up`.
5. Generation seeds are constrained to positive integers; the prior XOR seed
   collision cannot produce zero.

No generated output from run A is repaired or reused.

## Conditions and predictions

The three conditions, fresh suite size, and module provenance remain as in the
original preregistration.

Frozen predictions are retained:

- Monolithic behavioral-gate passes: at most 3/6.
- Protected-control behavioral-gate passes: at least 5/6.
- Independently generated behavioral-gate passes: at least 4/6.
- Protected-control has the highest mean fresh target rate.
- Protected-control produces a fresh score win in at least two lineages.
- At least one modular policy jointly improves motion accuracy and target rate.

The corrected result root must end in `_b`; run A must not be overwritten.

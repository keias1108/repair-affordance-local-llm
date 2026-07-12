# Local spec-v1 → failure → spec-v2 preregistration

## Question

Can a local Gemma abstraction role use new failures from its own implemented
policy to revise its previous algorithm specification, and does that revision
produce a better fresh policy than recompiling spec v1 under the same compiler
seeds?

## Frozen lineages

Use the three true-contrast lineages whose blind v1 implementations were
development-positive and fresh-positive. For each lineage freeze its local spec
v1, implemented policy v1, and identity. Evaluate policy v1 on one new shared
six-episode public revision suite and persist full diagnostics.

## Revision conditions

1. `new_failures`: spec v1, policy v1, complete new public report and diagnostics.
2. `diagnostics_redacted`: identical inputs and aggregate/component metrics, but
   diagnostics removed.
3. `contexts_swapped`: identical diagnostics with amber/blue labels exchanged;
   all other fields remain unchanged.
4. `v1_recompile`: no abstraction call; recompile the frozen v1 spec.

The v2 abstraction output uses the same typed algorithm fields as v1 plus a
`revision_summary`. It may revise only changes supported by supplied evidence.

## Blind implementation and evaluation

Each lineage-condition spec is implemented with the same two compiler seeds.
The improved blind compiler prompt explicitly repeats the one-source-line-per-
`policy_lines` contract. Every runtime-valid and invalid implementation is
evaluated on development suites. After all calls finish, every implementation
is evaluated on one common new 32-episode suite; no fresh result is fed back.

Primary outcome is paired fresh-score change from v1 recompilation to each v2
under the same lineage and compiler seed. Secondary outcomes are spec additions
for context-specific state, `feedback.context`, inverse action lookup,
exploration, prediction consistency, and local conflict overwrite.

This is an exploratory three-lineage pilot. Compiler failures remain outcomes,
and context-swapped diagnostics are an adversarial control rather than a natural
scar.

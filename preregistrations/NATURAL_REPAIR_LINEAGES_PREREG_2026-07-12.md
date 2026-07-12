# Natural model-generated repair lineages: preregistration

## Objective

Test whether representation traits produced by Gemma during an earlier repair
predict the repairability of later descendants, without a human editing the
inherited source between generations.

## Generation 1 to generation 2

One frozen Gemma control-v1 source has a concrete cold-start failure:

```text
empty mapping -> action "idle" -> invalid action
```

Gemma independently repairs that same v1 under 20 new generation seeds. Every
resulting v2 source is preserved byte-for-byte, including comments, names, and
control flow.

V2 selection uses behavior only. A parent is eligible for the second repair if
it:

1. is runtime valid;
2. passes cold-start, context-ownership, and known inverse-control gates;
3. fails acquisition with the canonical one-command local optimum: after
   learning `up -> left`, every action in the acquisition trace remains `up`.

V2 policies that already pass acquisition are reported separately as direct
generalization and are not given the second failure.

## Genotype handling

Exact duplicate v2 source texts are grouped by digest. In first-generation
order, up to eight unique eligible source genotypes are retained. Selection
does not inspect comments or other semantic features.

Each selected v2 genotype receives the same partial-mapping failure and runtime
`valid_actions` interface under five new shared v3 generation seeds. This yields
up to 40 v3 descendants after 20 v2 generation calls.

## Frozen seeds

V2 seeds:

```text
1529915072, 241685640, 440535966, 1405306258, 699269502,
1728955040, 1619198599, 2043822850, 1460541736, 1022991485,
261055107, 656728271, 812442296, 775051600, 869510025,
1089490941, 100495125, 1685444688, 1436446025, 1536855168
```

Shared v3 seeds:

```text
992747957, 1069528577, 1206796798, 517060, 374748415
```

None were used in the preceding comment factorials.

## Representation measurements

These features are recorded but never used for selection:

- complete inherited comment text;
- whether comments mention cold start, missing mapping, valid motion/action, or
  feedback;
- line and character count;
- exact source digest;
- early-return and identifier surface features.

The primary parent outcome is descendant acquisition passes out of five.

## Frozen predictions

- At least 12/20 v2 generations enter the canonical eligible local optimum.
- At least three unique eligible v2 source genotypes are produced.
- At least one parent genotype produces at least 3/5 acquisition-capable v3
  descendants.
- Descendant pass rates differ by at least two attempts out of five between the
  most and least repairable eligible parent genotypes.
- Parents whose own generated comments preserve both an unknown/missing-mapping
  concept and a feedback-gathering concept have a higher pooled descendant pass
  rate than parents without that conjunction.

The last comparison is observational across natural model outputs. It can show
predictive heredity but not isolate comment causality; the controlled comment
factorials provide the separate causal evidence.

## Claim boundary

This remains an interface-supported repair ecology: the harness supplies both
failure observations, behavioral selection, and the v3 runtime action set. The
experiment tests self-produced representational heredity inside that ecology,
not unconstrained autonomous evolution.


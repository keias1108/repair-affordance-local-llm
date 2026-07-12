# Repair Affordance in Local-LLM Program Revision

Compact Zenodo release candidate v0.1: **documents plus central evidence**.

## Bounded claim

A natural two-generation cumulative improvement lineage was observed once in a
12B-class local LLM program-repair process without human editing of the
intermediate source. Controlled experiments also found that execution-inert
semantic representation in parent code that was behaviorally identical across
1,672 enumerated test cases can strongly change subsequent LLM repair
probability under the frozen protocol.

This package does not claim completed autonomous self-improvement, general
evolution, model-weight learning, or a new learning algorithm.

![Natural lineage and paired comment control](paper/figures/repair-lineage-and-comment-control.svg)

## Contents

```text
paper/                 English research note and reusable SVG/Mermaid figure
docs/                  public summaries, lineage, claims, limitations, guide
evidence/summaries/    frozen machine-readable central results
evidence/natural_lineage/
                       successful unedited parent, prompt, response, child, result
evidence/representative_failures/
                       invalid, strict, and post-hoc examples
preregistrations/      preregistrations directly tied to central claims
scripts/               frozen-table verifier only
metadata/              environment, exact local model manifest, and Zenodo draft
manifest/              selection record and file inventory
```

The complete application source, tests, full attempt trees, early SCAR logs,
screenshots, personal exploratory notes, and unrelated side branches are not in
this compact package. They remain in the source workspace and may be released
separately as an optional archive.

## Read first

1. `paper/RESEARCH_NOTE.md`
2. `docs/PUBLIC_RESULT_SUMMARY.md`
3. `docs/EXPERIMENT_LINEAGE.md`
4. `docs/CLAIMS_AND_EVIDENCE.md`
5. `docs/LIMITATIONS_AND_INVALID_RUNS.md`
6. `docs/REPRODUCTION_GUIDE.md`
7. `docs/MODEL_PROVENANCE.md`
8. `docs/EXPERIMENT_COSTS.md`

## Verify

```bash
python3 scripts/build_public_tables.py --check
sha256sum -c SHA256SUMS
```

## License

Original project code, documentation, and curated research artifacts in this
package are licensed under Apache-2.0. Model weights are not included and remain
subject to their own license.

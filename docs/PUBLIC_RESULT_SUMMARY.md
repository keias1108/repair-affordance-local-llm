# Public result summary

## Scope

This project studies failure-conditioned program generation and repair by a
locally served 11.9B Q4_K_M Gemma-family model, recorded under the Ollama tag
`gemma4:12b`, in a synthetic hidden-mapping environment.
It does not study model-weight training or claim a completed autonomous
self-improvement system.

## Bounded central claim

> A natural two-generation cumulative improvement lineage was observed once in
> a 12B-class local LLM program-repair process without human editing of the
> intermediate source. Controlled experiments also found that execution-inert
> semantic representation in parent code that was behaviorally identical
> across 1,672 enumerated test cases can strongly change subsequent LLM repair
> probability under the frozen protocol.

## Three strongest results

1. **Natural cumulative lineage:** one of forty natural v3 descendants acquired
   all four commands and improved from 41.0448 to 56.0853 on the same frozen
   32-episode suite. Its v2 parent source was inherited without human edits.
2. **Finite-grid-matched source control:** semantically aligned comments
   produced 10/20 acquisition passes versus 0/20 for neutral comments; control
   flow and identifier-name main effects were each 5/20 versus 5/20.
3. **Length- and grammar-matched comment direction:** aligned comments produced
   7/10 passes, neutral comments 0/10, and misleading comments 0/10. The aligned
   function-header condition passed 5/5.

The source-form comparisons are paired by generation seed. The 20 rich versus
neutral pairs were rich-only success 10, neutral-only 0, both-success 0, and
both-failure 10 (two-sided exact McNemar `p = 0.001953`). The 10 aligned versus
neutral pairs were 7, 0, 0, and 3 respectively (`p = 0.015625`). These are not
treated as independent 40- or 20-trial Bernoulli samples. Five generation seeds
are reused across source forms/locations, so the McNemar values are descriptive
paired analyses and do not model residual within-seed clustering.

“Repair affordance” is a provisional operational term here. It means empirical
descendant success under a frozen combination of parent source, repair prompt,
model, runtime interface, and failure report—not an intrinsic property of code.

The natural and controlled evidence must remain separate: comment manipulation
changed controlled repair outcomes, while an aligned model-generated comment
merely co-occurred with the sole successful natural lineage. The natural case
does not establish that the comment alone caused success.

## Important precursor results

- Exact dense 2,048-character history produced 3/16 positive online-mapping
  policies versus 0/16 with zero history; all three transferred to a common
  unseen suite.
- Candidate code was compressed by local Gemma into a specification and blindly
  reimplemented into three true-contrast fresh-positive policies. Swapped labels
  also produced four, so score-label learning was not established.
- Minimal matched evidence yielded context-specific mapping selection in 3/3
  lineages, but integration lost inverse control.
- Isolated forward-table inversion reached 24/24 joint accuracy, while reverse
  table presentation reached only 8/24.
- Corrected protected modular composition yielded 6/6 fresh wins at mean score
  55.0783, but the controller was harness-authored.

## Strong negative results

- New failure diagnostics did not create an improved local spec v2.
- Active diagnostic queries produced 0/3 context-specific revisions.
- Cross-model partial-mapping repair produced 0 acquisition passes.
- The natural cumulative process succeeded only 1/40 times.
- A long fixed/rolling 2,048-character run accepted 0/32 successors.

## Invalid and post-hoc evidence

- Modular composition A is invalid because its feedback API contract was wrong.
- Runtime replication strictly produced 0/20 passes; a post-hoc audit enabling
  standard builtin `next` found 4/20 without editing generated source.
- Ornith and Qwen cross-model results required a post-hoc literal-code transport
  audit after they returned Python instead of requested JSON.
- Residual Observatory is an exploratory side branch and is not evidence for the
  main repair lineage.

See `paper/RESEARCH_NOTE.md`, `docs/EXPERIMENT_LINEAGE.md`, and
`docs/CLAIMS_AND_EVIDENCE.md` for the complete audit.

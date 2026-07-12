# Limitations, invalid runs, and post-hoc corrections

## Global limitations

1. **Model and task concentration.** The main evidence is from one locally
   served 11.9B Gemma-family artifact, recorded under the Ollama tag
   `gemma4:12b`, and one synthetic hidden-mapping task family.
2. **Rare natural success.** The unedited cumulative lineage occurred in 1/40
   descendants and one of eight tested parents.
3. **No weight learning.** Improvement occurs through generated program
   artifacts and in-context repair, not parameter updates.
4. **Harness involvement.** The harness creates tasks, selects behavioral
   failures, freezes suites, provides gates, and in later work exposes
   `valid_actions` at runtime.
5. **Generation nondeterminism.** Identical prompts and nominal seeds did not
   guarantee byte-identical Ollama responses.
6. **Compiler/runtime invalidity.** Many conditions have source-generation,
   schema, syntax, or runtime failures. Valid-only averages can be biased.
7. **Small, paired cells.** Most factorial cells use five or fewer calls.
   Generation seeds are paired across conditions and variants derive from a
   shared base source; calls are not independent Bernoulli samples. Results are
   mechanism evidence, not population estimates.
8. **Suite boundaries.** Different experiment stages use different frozen suite
   digests. Scores must not be ranked across suites unless the artifacts were
   explicitly re-evaluated together.
9. **Representation controls.** Comments were matched on characters, words, and
   broad grammar, not tokenizer counts or lexical frequency.
10. **Natural association versus controlled causality.** Natural parent comments
    are observational. The source-form experiments isolate human-controlled
    changes but are no longer natural lineages.
11. **Model provenance.** The full local Ollama manifest, generated Modelfile,
    digests, quantization, template, parameters, and license are recorded. The
    upstream conversion recipe and official-name status of the local
    `gemma4:12b` tag remain unresolved.
12. **Finite behavior grid.** “Behaviorally matched” means identical outputs on
    all 1,672 enumerated cases used here, not mathematical equivalence for every
    possible Python input.
13. **No external replication.** No second task family, hardware stack, or
    independent research group has reproduced the central result.

## Invalid run: modular composition A

Path: `frontier_runs/modular_policy_composition_gemma4_20260711_a`

The generation prompt and gates treated feedback as if it had attributes such
as `feedback.context`; the runtime supplied Python dictionaries. This was a
harness/API contract error, not evidence that modular composition is impossible.
The run must not support any positive or negative algorithmic claim. Corrected
run B is a separate experiment and does not overwrite A.

## Invalid planned exact condition: history-seed crossover

Path: `frontier_runs/history_seed_crossover_gemma4_20260711_a`

The planned `exact_2048` condition preserved the history body but changed a
wrapper field, changing the prompt token count. It was therefore not an exact
replay. The planned crossover is not evidence against the exact prompt. A later
byte-identical replay was useful but is a post-hoc diagnostic.

## Preregistered result versus post-hoc `next` audit

Path: `frontier_runs/runtime_action_universe_replication_gemma4_20260712_a`

- Strict preregistered result: 0/20 acquisition, 15/20 runtime-valid.
- Cause discovered after completion: five generated policies used ordinary
  Python `next`, absent from the sandbox safe builtins.
- Post-hoc audit: generated source unchanged, `next` enabled, 20/20 runtime-valid
  and 4/20 acquisition passes.

The 4/20 result is an exploratory compatibility-normalized reinterpretation.
It must never be reported as the preregistered endpoint. The final runtime now
includes `next`, and the correction is explicit in `policy_runtime.py`.

## Cross-model transport confound

Path: `frontier_runs/partial_mapping_cross_model_repair_20260712_a`

Gemma returned the requested structured JSON and failed acquisition 0/4. Ornith
and Qwen usually returned literal Python, so the planned parser rejected all
eight before runtime evaluation. A post-hoc audit extracted one literal
`select_action` function or code fence without semantic edits. Ornith then ran
4/4 and Qwen 1/4; both remained 0 acquisition. The normalized result is
exploratory and does not establish general model ranking.

## Long-lineage bookkeeping issue

Path: `frontier_runs/long_2048_lineages_gemma4_20260711_a`

New long-condition labels were omitted from a carry-condition bookkeeping set,
creating unused note-parent archive copies. The author parent and evaluated
candidate were supplied by an explicit override branch, and no candidate was
accepted. The issue did not change the reported 0/32 plateau, but it is retained
as an implementation note.

## Compiler failure versus algorithmic failure

The package distinguishes:

- author-contract invalidity;
- malformed JSON or output transport;
- Python syntax/validation failure;
- missing runtime builtin or API mismatch;
- executable policy that fails the behavioral gate;
- executable policy that passes local gates but does not improve fresh score.

A score of zero cannot be interpreted as an algorithmic zero without inspecting
the corresponding error field and generated source.

## Residual Observatory exclusion

The anonymous-sensor Residual Observatory is retained as an exploratory side
branch. It tests state-partition invention after the harness announces residual
contradictions. It is not a downstream test of the online-mapping artifact
lineage and must not be aggregated with main repair results.

## License and authorship limits

The project adopts Apache-2.0 for original code, documentation, and curated
research artifacts. Model licenses and model weights remain separate, and model
weights are not included. OpenAI Codex and another GPT system assisted code
development, analysis, and interpretation; the human author must approve the
final text and assumes responsibility for release claims.

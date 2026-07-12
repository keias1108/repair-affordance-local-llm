# Reproduction guide

## Reproduction levels

### Level 1: verify the frozen package without model calls

This is the recommended first step for the compact document-and-evidence
package and is sufficient to regenerate the public key-results table.

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python scripts/build_public_tables.py --check
sha256sum -c SHA256SUMS
```

The table script reads frozen `summary.json` files and exits nonzero if expected
central numbers have changed.

### Level 2: inspect the successful lineage and frozen summaries

No LLM is needed to compare the saved parent, child, prompt, raw response, and
gate result. The compact package includes these under `evidence/natural_lineage/`
plus the central frozen summaries under `evidence/summaries/`.

The compact package intentionally omits the complete application, test suite,
and attempt-level run trees. Those remain in the private source workspace and
can be released separately as an optional full archive.

### Level 3: re-run local-LLM generation

Requirements:

- Linux or WSL2;
- Python 3.11 or later (recorded runs used 3.12.3);
- Ollama 0.30.11 for the closest runtime match;
- the exact locally served Gemma-family artifact recorded under the Ollama tag
  `gemma4:12b`, if legitimately available;
- sufficient GPU memory for an 11.9B Q4_K_M model;
- Ollama API at `http://127.0.0.1:11434`.

The compact package alone is not a full LLM rerun bundle. With the separately
released full source archive, an example command is:

```bash
ollama serve
.venv/bin/python scripts/run_natural_repair_lineages.py \
  --root frontier_runs/reproduction_natural_lineages
```

Do not overwrite the packaged runs. Use a new output directory.

## Recorded model information

```text
tag: gemma4:12b (local Ollama tag; official upstream-name status unresolved)
architecture: gemma4
parameters: 11.9B
quantization: Q4_K_M
context length: 262144
embedding length: 3840
Ollama version: 0.30.11
paired-protocol model digest:
  4eb23ef187e2c5462566d6a1d3bbbc2f1346d0b4327cbb66d58fffbcc9b2b05c
current local model blobs:
  sha256-1278394b693672ac2799eadc9a83fd98259a6a88a40acfb1dcaa6c6fc895a606
  sha256-675ad6e68101ca9413ec806855c452362f0213f2dfc5800996b086fdb8119842
```

The release includes the complete local Ollama manifest and generated
Modelfile under `metadata/model/`; see `docs/MODEL_PROVENANCE.md`. The exact
upstream conversion recipe remains unavailable. The release does not contain
model weights.

## Inference settings

- Early paired/history protocols: temperature 0.2, `num_predict=1800`.
- Contrastive and revision scripts: see each request payload; generally
  temperature 0.2 and caps near 1,800.
- Later function-module repairs: temperature 0.2, `num_predict=1100` or 1200.
- `think=false` was used in the later structured module calls.
- `keep_alive=30m` was commonly used.
- Seeds are embedded in preregistrations, manifests, and runners.

Ollama sampling was not byte-deterministic for repeated nominally identical
requests. Reproduction should compare distributions and behavioral gates, not
expect identical raw text.

## Policy sandbox contract

Generated source is AST-validated. Imports, global/nonlocal statements,
asynchronous constructs, and selected unsafe syntax are forbidden. Evaluation
workers receive address-space and CPU limits. The final safe builtin set is
defined in `frontier_garden/policy_runtime.py` and includes standard collection
and numeric helpers plus `next`.

The historical runtime-action replication was executed before `next` was added.
Its strict and post-hoc results are both preserved.

## Suite integrity

Later repair experiments share a frozen suite digest:

```text
ac2427e2b7063bc4
32 episodes x 80 steps
```

Earlier experiments use other suite digests, including `d5327d34427acfa5`
for contrastive abstraction. Never compare raw scores across suite digests as
if they were one leaderboard.

## Package contents versus optional archive

The compact Zenodo candidate includes the research documents, central summary
JSON, direct successful-lineage evidence, representative invalid/post-hoc
evidence, preregistrations, and the table verifier. The optional full archive
would add complete run trees, source code, tests, raw early runs, SCAR logs, and
side branches. It should exclude `.venv`, caches, model blobs, credentials, and
generated web state.

## Known environment gaps

- No Git history or commit hash exists because the source directory is not a Git
  repository.
- The exact GPU model and driver snapshot were not recorded in every manifest.
- The local model's public origin is not documented in the repository.
- Publication DOI, GitHub URL, and release date are pending.

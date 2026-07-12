# Model provenance record

## Public-safe identification

The primary artifact is described as **a locally served 11.9B Gemma-family
model, recorded under the Ollama tag `gemma4:12b`**. The local tag resolves at
`registry.ollama.ai/library/gemma4/12b`, but this package does not treat the tag
as proof of an official upstream model name or conversion recipe.

## Recorded runtime metadata

- Ollama version: 0.30.11
- Architecture: `gemma4`
- Parameter count: 11.9B
- Quantization: Q4_K_M
- Context length: 262,144
- Embedding length: 3,840
- Model digest recorded by paired protocols:
  `4eb23ef187e2c5462566d6a1d3bbbc2f1346d0b4327cbb66d58fffbcc9b2b05c`
- Model blob: `sha256:1278394b693672ac2799eadc9a83fd98259a6a88a40acfb1dcaa6c6fc895a606`
- Projector blob: `sha256:675ad6e68101ca9413ec806855c452362f0213f2dfc5800996b086fdb8119842`
- Config blob: `sha256:c805f5b265d8e695c44f4065dfc368206cd8026447604925fef8db57ee32ee23`
- Template: `{{ .Prompt }}`
- Renderer/parser: `gemma4` / `gemma4`
- Model-default parameters: temperature 1, top_k 64, top_p 0.95
- Reported license: Apache-2.0
- Custom Modelfile: no author-created custom Modelfile was identified; the
  included file is Ollama's generated reconstruction for the installed tag.

Experiment runners override model defaults where documented, most commonly
temperature 0.2 and experiment-specific output caps. The exact local manifest
and full generated Modelfile are preserved in `metadata/model/`.

## Hardware observed during release preparation

- GPU: NVIDIA GeForce RTX 5070 Ti
- VRAM reported by `nvidia-smi`: 16,303 MiB
- Driver: 610.62

This hardware snapshot was recorded during release preparation. The individual
run summaries did not preserve per-run GPU telemetry, so it is not presented as
a cryptographic guarantee of the hardware used for every call.

## Unresolved provenance

The exact upstream checkpoint URL, conversion command, and pull timestamp are
not recoverable from the local Ollama manifest alone. Model weights are not
redistributed. A reproducer should use the recorded blobs if legitimately
available or disclose a substitute model and treat the run as a replication,
not an exact replay.
